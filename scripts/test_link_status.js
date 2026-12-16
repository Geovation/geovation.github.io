const assert = require("node:assert/strict");
const fs = require("node:fs");
const test = require("node:test");
const vm = require("node:vm");
const path = require("node:path");

test("only broken links and redirects are annotated, including dynamically added links", async function () {
  class Element {
    constructor(tag, href) {
      this.tag = tag;
      this.href = href;
      this.protocol = href ? new URL(href).protocol : "";
      this.children = [];
      this.attributes = {};
      this.nodeType = 1;
    }

    append(child) { this.children.push(child); }
    setAttribute(name, value) { this.attributes[name] = value; }
    getAttribute(name) { return this.attributes[name]; }
    matches(selector) { return selector === "a[href]" && this.tag === "a" && !!this.href; }
    querySelector(selector) {
      return this.children.find(child => selector === ".link-status" && child.className.startsWith("link-status ")) || null;
    }
    querySelectorAll(selector) { return this.children.filter(child => child.matches(selector)); }
  }

  const unverified = new Element("a", "https://example.com/unverified");
  const broken = new Element("a", "https://example.com/broken");
  const redirect = new Element("a", "https://example.com/redirect");
  const body = new Element("body");
  let observer;
  const document = {
    currentScript: { dataset: { resultsUrl: "/results.json" } },
    baseURI: "https://site.example/",
    body,
    createElement: tag => new Element(tag),
    getElementById: id => body.children.find(child => child.id === id),
    querySelectorAll: () => [unverified, broken]
  };
  const report = {
    checked_at: new Date().toISOString(),
    links: {
      [unverified.href]: { status: "unverified", reason: "HTTP 403" },
      [broken.href]: { status: "broken" },
      [redirect.href]: { status: "redirect", destination: "https://example.com/new" }
    }
  };
  const source = fs.readFileSync(path.join(__dirname, "../assets/js/link-status.js"), "utf8");
  vm.runInNewContext(source, {
    document, URL, Node: { ELEMENT_NODE: 1 }, console,
    fetch: async () => ({ ok: true, json: async () => report }),
    MutationObserver: class {
      constructor(callback) { observer = callback; }
      observe() {}
    }
  });
  await new Promise(resolve => setImmediate(resolve));

  assert.equal(unverified.children.length, 0);
  assert.equal(unverified.getAttribute("aria-describedby"), undefined);
  assert.equal(broken.children[0].textContent, "Broken link");
  assert.equal(broken.getAttribute("aria-describedby"), "link-status-description-broken");

  const dynamicUnverified = new Element("a", unverified.href);
  observer([{ addedNodes: [dynamicUnverified, redirect] }]);
  assert.equal(dynamicUnverified.children.length, 0);
  assert.equal(dynamicUnverified.getAttribute("aria-describedby"), undefined);
  assert.equal(redirect.children[0].textContent, "Redirects");
  assert.equal(redirect.children[0].title, "Redirects to https://example.com/new");
  assert.equal(redirect.getAttribute("aria-describedby"), "link-status-description-redirect");
});
