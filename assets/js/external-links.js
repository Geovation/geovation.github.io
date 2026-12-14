const externalSites = JSON.parse(document.currentScript.dataset.externalSites);
const newTabDescription = document.createElement("span");
newTabDescription.id = "external-link-new-tab-description";
newTabDescription.className = "sr-only";
newTabDescription.textContent = "Opens in a new tab";
document.body.append(newTabDescription);

function updateExternalLink(link) {
  const isOtherSite = externalSites.some(function (site) {
    const url = new URL(site);
    const path = url.pathname.replace(/\/+$/, "");
    return link.origin === url.origin && (link.pathname === path || link.pathname.startsWith(path + "/"));
  });
  if (!/^https?:$/.test(link.protocol) || (link.origin === window.location.origin && !isOtherSite)) return;

  link.target = "_blank";
  link.relList.add("noopener", "noreferrer");

  if (!/opens in a new tab/i.test(link.textContent) || link.hasAttribute("aria-label") || link.hasAttribute("aria-labelledby")) {
    const descriptions = (link.getAttribute("aria-describedby") || "").split(/\s+/).filter(Boolean);
    if (!descriptions.includes(newTabDescription.id)) {
      descriptions.push(newTabDescription.id);
      link.setAttribute("aria-describedby", descriptions.join(" "));
    }
  }

  if (!link.textContent.includes("\u2197") && !link.querySelector(".essential-reading-icon, .external-link-indicator")) {
    const indicator = document.createElement("span");
    indicator.className = "external-link-indicator";
    indicator.setAttribute("aria-hidden", "true");
    indicator.textContent = " \u2197";
    link.append(indicator);
  }
}

document.querySelectorAll("a[href]").forEach(updateExternalLink);

new MutationObserver(function (mutations) {
  mutations.forEach(function (mutation) {
    mutation.addedNodes.forEach(function (node) {
      if (node.nodeType !== Node.ELEMENT_NODE) return;
      if (node.matches("a[href]")) updateExternalLink(node);
      node.querySelectorAll("a[href]").forEach(updateExternalLink);
    });
  });
}).observe(document.body, { childList: true, subtree: true });
