const linkStatusUrl = document.currentScript.dataset.resultsUrl;
const linkStatusLabels = {
  broken: "Broken link",
  redirect: "Redirects",
  unverified: "Link could not be verified"
};

function linkStatusKey(url) {
  const parsed = new URL(url, document.baseURI);
  parsed.hash = "";
  return parsed.href;
}

fetch(linkStatusUrl)
  .then(function (response) {
    if (!response.ok) throw new Error("HTTP " + response.status);
    return response.json();
  })
  .then(function (report) {
    const checkedAt = Date.parse(report.checked_at);
    if (!Number.isFinite(checkedAt) || Date.now() - checkedAt > 72 * 60 * 60 * 1000 || !report.links || typeof report.links !== "object") {
      throw new Error("Link-check results are invalid or more than 72 hours old");
    }

    const results = new Map(Object.entries(report.links).map(function ([url, result]) {
      return [linkStatusKey(url), result];
    }));

    function annotate(link) {
      if (!/^https?:$/.test(link.protocol)) return;
      const result = results.get(linkStatusKey(link.href));
      const label = result && linkStatusLabels[result.status];
      if (!label || link.querySelector(".link-status")) return;

      const status = document.createElement("span");
      status.className = "link-status link-status--" + result.status;
      status.textContent = label;
      status.setAttribute("aria-hidden", "true");
      if (result.status === "redirect" && result.destination) {
        status.title = "Redirects to " + result.destination;
      } else if (result.status === "unverified" && result.reason) {
        status.title = result.reason;
      }
      link.append(status);

      const id = "link-status-description-" + result.status;
      if (!document.getElementById(id)) {
        const description = document.createElement("span");
        description.id = id;
        description.className = "sr-only";
        description.textContent = label;
        document.body.append(description);
      }
      const descriptions = (link.getAttribute("aria-describedby") || "").split(/\s+/).filter(Boolean);
      if (!descriptions.includes(id)) {
        descriptions.push(id);
        link.setAttribute("aria-describedby", descriptions.join(" "));
      }
    }

    document.querySelectorAll("a[href]").forEach(annotate);
    new MutationObserver(function (mutations) {
      mutations.forEach(function (mutation) {
        mutation.addedNodes.forEach(function (node) {
          if (node.nodeType !== Node.ELEMENT_NODE) return;
          if (node.matches("a[href]")) annotate(node);
          node.querySelectorAll("a[href]").forEach(annotate);
        });
      });
    }).observe(document.body, { childList: true, subtree: true });
  })
  .catch(function (error) {
    console.warn("Could not load link-check results:", error);
  });
