# CatalyST docs

The developer and data portal created by the [Geovation](https://geovation.uk/) Tech Team for geospatial, environmental, and PropTech startups.

- **Live site:** [https://geovation.github.io/catalyst-docs/](https://geovation.github.io/catalyst-docs/)

## Structure

- `index.md` — Portal home with quick links and overview.
- `catalist/` — Dataset directory synced from [Geovation/catalist](https://github.com/Geovation/catalist).
- `handbook/` — Startup tech handbook passed to every cohort.
- `working-with-tech-team/` — How startups work with the Tech Team, clinics, POCs, and team members.
- `tech-team/` — Public tech team onboarding, coding standards, and guidance for the Cayman project theme.
- `assets/project-theme/` — Copyable Cayman stylesheet for individual project sites.
- `partner-data/` — Hub for partner datasets and platforms:
  - `os-data/` — Ordnance Survey NGD, APIs, More than Maps, and Ellipsis Drive.
  - `hmlr-data/` — HM Land Registry National Polygon Service, Price Paid Data, and UPRN spine.
  - `environmental-satellite-data/` — Defra registers, NERC science, and Earth Observation Data Hub (SAC).
  - `licensing/` — Data licensing progression from prototype to pilot validation and commercial launch.
- `tools-and-guides/` — Developer guides and open-source tools:
  - `basemaps/` — Practical guide to vector vs raster basemaps and hosting OS Open Zoomstack with catalyst-open-zoomstack.
  - `os-ngd-apis/` — OS NGD API query patterns and Murray's Catalyst wrappers.
  - `ons-geography/` — UK statistical boundaries, postcode lookups, and proxy APIs.
  - `gb-names/` — Guide to the GB name index tool and client-side JavaScript library.
  - `desktop-gis/` — QGIS quickstart and GDAL/OGR conversion one-liners.
  - `patterns/` — Example workflows for prototypes and proofs of concept with Mermaid diagrams.
  - `glossary/` — Plain-English startup definitions for geospatial acronyms, coordinates, and property terms.
  - `code-examples/` — Direct links to individual Python labs in Geovation/code_examples_labs, without copying their code.
  - `testing-your-idea/` — Customer discovery, value propositions, and small experiments for startup founders.

## Brand and style guidelines

Geovation is run by Ordnance Survey in partnership with HM Land Registry, Defra, NERC, and Satellite Applications Catapult.

### Palette

| Role          | Colour           | Hex                   | Usage                                      |
| :------------ | :--------------- | :-------------------- | :----------------------------------------- |
| **Brand**     | Geovation Gold   | `#F7A70B`             | Primary buttons, active nav border, badge  |
| **Brand Dark**| Geovation Amber  | `#F56F0E`             | Button hover, active accents               |
| **Headings**  | Deep Slate       | `#191100` / `#111827` | Page titles, headings                      |
| **Links**     | Dark Slate       | `#111827`             | Accessible copy links (underlined)         |
| **Surfaces**  | Clean White/Light| `#FFFFFF` / `#F8F9FA` | Neutral flat cards, sidebar, code blocks   |
| **Dividers**  | Muted Grey       | `#E9ECEF`             | Subtle flat dividers, table lines          |
| **Text**      | Slate Body       | `#2C3437` / `#374151` | Accessible copy                            |

Variables are defined in `_sass/custom/setup.scss` and mapped in `_sass/color_schemes/geovation.scss`.

### Writing rules

- **Sentence case:** All headings and nav labels use sentence case (e.g. `Startup tech handbook`).
- **Short & practical:** Keep pages concise and starter-oriented. Avoid long essays.
- **Vendor-agnostic:** We don't sell software or push products; we can describe the things we like but choose the tool to fit the problem.
- **Evergreen:** Link to provider pricing/plans rather than hardcoding transient figures.
- **Further reading:** Present recommended external blog posts and similar articles with the `essential_reading.html` include.

## Markdown conventions

### Page frontmatter

```yaml
---
title: Page title in sentence case
nav_order: 3
has_children: false
published: true
---
```

### Callouts

```markdown
{: .note }

> **Pro tip:** Default to vector tiles for web apps.

{: .important }

> Restrict OS Data Hub API keys by domain or IP.
```

### Tables of contents

Use the theme's built-in child-page table of contents on section landing pages rather than duplicating its links in the page content. Add a concise `summary` to each child page's frontmatter to show its description beside the link. For synced Catalist pages, set summaries using path-scoped frontmatter defaults in `_config.yml` so the sync cannot overwrite them.

The local child-navigation include preserves the theme's page discovery and ordering, displaying numbered links with prominent titles and muted descriptions below. Set `nav_title` to customise a sidebar label without changing the page's `title` or its children's `parent` values. For synced pages, keep `nav_title` in path-scoped defaults alongside the summaries.

Home page cards use the same `nav_order` and parent relationships as the sidebar. Add `portal_summary` to a top-level page or its child to include it; a child's parent must also have a card. For synced Catalist pages, set this in the path-scoped defaults instead of editing the synced Markdown.

Partner cards use `_data/partners.yml` and `_includes/partner_cards.html`. The logos are served by Geovation; update the data and corresponding brand styles together when partners change.

### Video embeds

```liquid
{% raw %}{% include youtube.html id="VIDEO_ID" title="Video title" %}{% endraw %}
```

### Helpful repository cards

Display GitHub repositories as styled cards without raw HTML:

```liquid
{% raw %}{% include repo_card.html
  repo="Geovation/catalyst-open-zoomstack"
  title="catalyst-open-zoomstack"
  tag="Shell & Python"
  docs_url="https://github.com/Geovation/catalyst-open-zoomstack#readme"
  description="Process nationwide OS Open Zoomstack .mbtiles into static vector tiles or serverless PMTiles."
  details="Hosting: assess object storage capacity, availability, and costs for your use."
%}{% endraw %}
```

- `repo`: GitHub organization and repository name (e.g. `Geovation/repo-name`).
- `title` (optional): Display title. Defaults to `repo`.
- `tag` (optional): Quiet technology label in the footer (e.g. `Python`, `DuckDB`, `Azure Functions`).
- `description` (optional): Plain-English summary of what the repository does.
- `details` (optional): Extra deployment or hosting guidance shown in a secondary footer.
- `url` (optional): Override target URL. Defaults to `https://github.com/{{ repo }}`.
- `docs_url` (optional): Documentation link. Defaults to the repository README.
- `tests_url` (optional): A verified test suite or workflow. Shown only when supplied.
- `demo_url` (optional): A deployed demo or interactive test harness, when the project provides one.
- `license` (optional): Verified code licence name, linked to `LICENSE` on the default branch. Omit when no licence is declared; do not infer a licence from the repository being public.

Cards use a repository icon and clear title above the description, with documentation and optional tests in a compact footer. An optional live demo is the primary action; technology and licence information remain secondary. External links announce that they open in a new tab. Show a verified code licence once; keep deployment guidance or separate source-data terms in `details`.

### Code snippets with title and description

Display copyable code snippets with a header, language indicator, and plain-English description:

```liquid
{% raw %}{% include code_snippet.html
  title="Generate PMTiles archive"
  description="Convert GeoJSON features into a single-file serverless vector tile archive."
  lang="bash"
  code="tippecanoe -o parcels.pmtiles -z14 --drop-densest-as-needed input.geojson"
%}{% endraw %}
```

Snippets are rendered through Jekyll's Markdown/Rouge pipeline, so `lang` controls syntax highlighting (for example `python`, `javascript`, `bash`, `sql`, or `html`). HTML inside code is escaped by the renderer. The title, language, description, and code share one light panel; the code sits in a lighter inset with padding on every side. Descriptions are not part of the copied code.

The tools and guides landing page explains that examples and starter tools need further work before production use. Do not recommend GitHub Pages as permanent production hosting; assess suitable hosting, availability, capacity, and costs instead.

For multiline snippets, use Liquid's `{% raw %}{% capture %}{% endraw %}` block:

```liquid
{% raw %}{% capture my_code %}
curl -fsSG 'https://api.os.uk/search/places/v1/postcode' \
  --data-urlencode 'postcode=EC1V1JN' --data-urlencode "key=$OS_API_KEY" \
  | jq '.results[0].DPA.ADDRESS'
{% endcapture %}
{% include code_snippet.html
  title="Search address by postcode"
  description="Query the OS Places API for an address record."
  lang="bash"
  code=my_code
%}{% endraw %}
```

### Progressive enhancement

- Catalist pages are synced from another repository. `assets/js/catalist.js` recognises metadata labels and groups each dataset heading, description, and metadata into a `.catalist-entry` card. Style these hooks locally rather than editing synced Markdown; the original content and anchors remain usable without JavaScript.
- The GB Names guide includes a small live search. `assets/js/place-search.js` loads the project's published browser client when a search is entered, shows up to five results, and reports empty/error states. No API keys or application backend are needed for the demo. Keep data attribution visible and review it when the source-data edition changes. The full harness link remains available without JavaScript.
- The Code examples page links to each lab on the upstream default branch (`master`). Update the index when scripts are added, renamed, or removed upstream; do not copy the scripts into this site.
- `assets/js/accessibility.js` makes overflowing code blocks, diagrams, and tables keyboard-focusable and updates them as the layout resizes. It preserves author-supplied tab order.
- `assets/js/diagram-lightbox.js` adds a fullscreen view after Mermaid diagrams render. The original diagram remains available if JavaScript or the dialog feature is unavailable.
- `assets/js/external-links.js` opens external HTTP(S) links in a new tab and indicates this visually and to screen readers. Internal and non-HTTP links retain their normal behaviour; without JavaScript, links use their authored targets.
- `assets/js/link-status.js` marks links using the latest nightly check. Links still work normally if results are unavailable or over 72 hours old.

### External link checks

The scheduled `check_external_links.yml` workflow checks external HTTP(S) links on published pages listed in the site's search index, including Catalist. It publishes `link-status.json` to the `link-check-results` branch; visitors' browsers fetch the results from GitHub. Run it manually with workflow dispatch when needed. Pages excluded from search and links generated only in the browser are not checked. Add other sites hosted on the same origin to `_data/external_sites.json` so they are recognised as external.

HTTP 404 and 410 responses are marked broken. Other errors, including access blocks and timeouts, are recorded as unverified but are not shown to visitors. Successful redirects are flagged except for HTTP-to-HTTPS upgrades and trailing-slash changes. Link fragments are not checked. If page discovery fails, the workflow fails without replacing the previous results.

## Accessibility checks

Scrollbars use contrasting slate thumbs and light tracks, retaining native sizing where supported and a 14px fallback otherwise. Forced-colour mode keeps system scrollbars; visibility still follows the browser and operating-system settings.

Check every built page with WCAG 2.2 A/AA automated rules at desktop and mobile widths. Also check keyboard navigation, visible focus, scrollable code/tables, text contrast, reflow, and live-search announcements. Automated results alone do not establish full accessibility conformance; review flagged manual checks and assistive-technology behavior separately.

## Local preview

```bash
bundle install
bundle exec jekyll serve
```

Open [http://localhost:4000](http://localhost:4000) to preview.
