function renderGeovationMermaid() {
  document.querySelectorAll("pre > code.language-mermaid").forEach(function (code) {
    const diagram = document.createElement("div");
    diagram.className = "mermaid";
    diagram.textContent = code.textContent;
    code.closest("pre").replaceWith(diagram);
  });

  mermaid.run({ querySelector: ".mermaid" });
}

mermaid.initialize({
  startOnLoad: true,
  theme: "base",
  themeVariables: {
    fontFamily: '"Lato", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif',
    fontSize: "13px",
    darkMode: false,
    primaryColor: "#ffffff",
    primaryBorderColor: "#92400e",
    primaryTextColor: "#191100",
    lineColor: "#92400e",
    secondaryColor: "#fff7e7",
    secondaryBorderColor: "#92400e",
    secondaryTextColor: "#191100",
    tertiaryColor: "#f8f9fa",
    tertiaryBorderColor: "#e9ecef",
    tertiaryTextColor: "#2c3437",
    clusterBkg: "#f1f3f5",
    clusterBorder: "#e2e8f0",
    edgeLabelBackground: "#ffffff",
    nodeBorder: "#92400e",
    mainBkg: "#ffffff"
  },
  flowchart: {
    curve: "basis",
    nodeSpacing: 40,
    rankSpacing: 45,
    padding: 16,
    useMaxWidth: true,
    htmlLabels: true
  }
});

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", renderGeovationMermaid);
} else {
  renderGeovationMermaid();
}
