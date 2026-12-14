#!/usr/bin/env python3
"""Check external links on the published site's searchable pages."""

import concurrent.futures
import datetime
import http.client
import html.parser
import ipaddress
import json
import pathlib
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request

SITE = "https://geovation.github.io/"
TIMEOUT = 15
USER_AGENT = "CatalyST-link-checker/1.0"
EXTERNAL_SITES_FILE = pathlib.Path(__file__).resolve().parent.parent / "_data" / "external_sites.json"


class LinkParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "a":
            href = dict(attrs).get("href")
            if href:
                self.links.append(href)


def without_fragment(url):
    return urllib.parse.urldefrag(url)[0]


def encode_url(url):
    parts = urllib.parse.urlsplit(url)
    path = urllib.parse.quote(parts.path, safe="/%:@!$&'()*+,;=-._~")
    query = urllib.parse.quote(parts.query, safe="/?%:@!$&'()*+,;=-._~")
    return urllib.parse.urlunsplit((parts.scheme, parts.netloc, path, query, ""))


def is_http(url):
    parsed = urllib.parse.urlsplit(url)
    return parsed.scheme in ("http", "https") and bool(parsed.hostname)


def request(url):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    return urllib.request.urlopen(req, timeout=TIMEOUT)


def read_site(url):
    with request(url) as response:
        return response.read().decode("utf-8")


def is_other_site(url, external_sites):
    target = urllib.parse.urlsplit(url)
    for site in external_sites:
        prefix = urllib.parse.urlsplit(site)
        path = prefix.path.rstrip("/")
        if (target.scheme, target.netloc.lower()) == (prefix.scheme, prefix.netloc.lower()) and (
            target.path == path or target.path.startswith(path + "/")
        ):
            return True
    return False


def discover_links(site=SITE):
    index = json.loads(read_site(urllib.parse.urljoin(site, "assets/js/search-data.json")))
    with EXTERNAL_SITES_FILE.open(encoding="utf-8") as file:
        external_sites = json.load(file)
    pages = {without_fragment(urllib.parse.urljoin(site, entry["relUrl"])) for entry in index.values()}
    pages.add(site)
    site_origin = urllib.parse.urlsplit(site).netloc.lower()
    if not pages or not index:
        raise ValueError("The published search index is empty")
    links = set()
    for page in sorted(pages):
        parsed_page = urllib.parse.urlsplit(page)
        if parsed_page.scheme not in ("http", "https") or parsed_page.netloc.lower() != site_origin:
            raise ValueError(f"Unexpected page in search index: {page}")
        parser = LinkParser()
        parser.feed(read_site(page))
        for href in parser.links:
            url = encode_url(urllib.parse.urljoin(page, href))
            parsed = urllib.parse.urlsplit(url)
            if is_http(url) and (parsed.netloc.lower() != site_origin or is_other_site(url, external_sites)):
                links.add(url)
    if not links:
        raise ValueError("No external links were found")
    return links


def is_public_host(url):
    host = urllib.parse.urlsplit(url).hostname
    try:
        addresses = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
    except socket.gaierror:
        return False
    return bool(addresses) and all(ipaddress.ip_address(item[4][0]).is_global for item in addresses)


class PublicRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not is_http(newurl) or not is_public_host(newurl):
            raise urllib.error.URLError("Redirect destination is not a public HTTP(S) host")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def meaningful_redirect(original, final):
    before = urllib.parse.urlsplit(original)
    after = urllib.parse.urlsplit(final)
    same_location = (
        before.netloc.lower() == after.netloc.lower()
        and before.path.rstrip("/") == after.path.rstrip("/")
        and before.query == after.query
    )
    return not (same_location and (before.scheme == after.scheme or (before.scheme, after.scheme) == ("http", "https")))


def check_link(url):
    try:
        if not is_public_host(url):
            return {"status": "unverified", "reason": "Host could not be verified as public"}
        opener = urllib.request.build_opener(PublicRedirectHandler())
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        with opener.open(req, timeout=TIMEOUT) as response:
            final = without_fragment(response.geturl())
        if meaningful_redirect(url, final):
            return {"status": "redirect", "destination": final}
        return None
    except urllib.error.HTTPError as error:
        if error.code in (404, 410):
            return {"status": "broken", "http_status": error.code}
        return {"status": "unverified", "reason": f"HTTP {error.code}"}
    except (urllib.error.URLError, http.client.HTTPException, TimeoutError, OSError, ValueError) as error:
        return {"status": "unverified", "reason": str(error)}


def main(output):
    links = discover_links()
    print(f"Checking {len(links)} external links", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        results = dict(zip(sorted(links), pool.map(check_link, sorted(links))))
    report = {
        "checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "links": {url: result for url, result in results.items() if result is not None},
    }
    with open(output, "w", encoding="utf-8") as file:
        json.dump(report, file, ensure_ascii=False, indent=2, sort_keys=True)
        file.write("\n")
    print(f"Recorded {len(report['links'])} links needing attention")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: check_external_links.py OUTPUT.json")
    main(sys.argv[1])
