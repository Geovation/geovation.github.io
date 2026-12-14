import http.client
import io
import json
import unittest
import urllib.error
from unittest.mock import patch

from scripts import check_external_links as checker


class DiscoveryTests(unittest.TestCase):
    def test_discovers_and_deduplicates_links_from_indexed_pages(self):
        site = "https://geovation.github.io/"
        index = {"1": {"relUrl": "/catalist/#entry"}, "2": {"relUrl": "/catalist/#other"}}
        pages = {
            site + "assets/js/search-data.json": json.dumps(index),
            site: '<a href="/catalist/">Internal</a><a href="mailto:test@example.com">Email</a>',
            site + "catalist/": '<a href="https://data.example/a b#one">Data</a>'
            '<a href="https://data.example/a%20b#two">Same data</a>'
            '<a href="https://geovation.github.io/gb-name-index/harness/">Other site</a>',
        }
        with patch.object(checker, "read_site", side_effect=pages.__getitem__):
            self.assertEqual(
                checker.discover_links(site),
                {"https://data.example/a%20b", "https://geovation.github.io/gb-name-index/harness/"},
            )

    def test_same_origin_other_site(self):
        sites = ["https://site.example/other/"]
        self.assertTrue(checker.is_other_site("https://site.example/other/page", sites))
        self.assertTrue(checker.is_other_site("https://site.example/other", sites))
        self.assertFalse(checker.is_other_site("https://site.example/other-site", sites))
        self.assertFalse(checker.is_other_site("https://different.example/other/", sites))

    def test_discovery_failure_does_not_produce_empty_report(self):
        with patch.object(checker, "read_site", return_value="{}"):
            with self.assertRaises(ValueError):
                checker.discover_links("https://site.example/")


class CheckTests(unittest.TestCase):
    def test_redirect_policy(self):
        source = "http://example.com/path"
        self.assertFalse(checker.meaningful_redirect(source, "https://example.com/path/"))
        self.assertTrue(checker.meaningful_redirect(source, "https://example.com/other"))
        self.assertTrue(checker.meaningful_redirect("https://example.com/path", source))
        self.assertTrue(checker.meaningful_redirect(source, "https://example.com/path?new=1"))

    @patch.object(checker, "is_public_host", return_value=True)
    @patch.object(checker.urllib.request, "build_opener")
    def test_statuses(self, build_opener, _public):
        url = "https://example.com/source"
        opener = build_opener.return_value
        response = opener.open.return_value.__enter__.return_value
        response.geturl.return_value = url
        self.assertIsNone(checker.check_link(url))
        response.geturl.return_value = "https://example.com/new"
        self.assertEqual(checker.check_link(url), {"status": "redirect", "destination": response.geturl()})
        for code, expected in [(404, "broken"), (410, "broken"), (403, "unverified"), (503, "unverified")]:
            opener.open.side_effect = urllib.error.HTTPError(url, code, "error", {}, io.BytesIO())
            self.assertEqual(checker.check_link(url)["status"], expected)
        opener.open.side_effect = urllib.error.URLError("timeout")
        self.assertEqual(checker.check_link(url)["status"], "unverified")
        opener.open.side_effect = http.client.InvalidURL("invalid URL")
        self.assertEqual(checker.check_link(url)["status"], "unverified")

    @patch.object(checker, "is_public_host", return_value=False)
    def test_private_host_is_not_requested(self, _public):
        self.assertEqual(checker.check_link("http://127.0.0.1/")["status"], "unverified")

    @patch.object(checker, "is_public_host", return_value=False)
    def test_redirect_to_private_host_is_blocked(self, _public):
        handler = checker.PublicRedirectHandler()
        with self.assertRaises(urllib.error.URLError):
            handler.redirect_request(None, None, 302, "", {}, "http://127.0.0.1/")


if __name__ == "__main__":
    unittest.main()
