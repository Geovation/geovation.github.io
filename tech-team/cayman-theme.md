---
title: Cayman project theme
parent: Tech team
nav_order: 3
summary: "A copyable Geovation stylesheet for GitHub Pages sites using Cayman."
---

# Cayman project theme

Use this stylesheet to give a project's [GitHub Pages Cayman theme](https://github.com/pages-themes/cayman) the same underlying (Geovation) style as CatalyST. It styles the header, links, headings, inline and fenced code, quotes, and tables while keeping Cayman's layout syntax highlighting.

## Add it to a project

1. In the project's `_config.yml`, select Cayman and set a project title and description:

   ```yaml
   theme: jekyll-theme-cayman
   title: UPRN lookup
   description: Find and explore Unique Property Reference Numbers.
   ```

2. Download [geovation-cayman.scss]({{ site.baseurl }}/assets/project-theme/geovation-cayman.scss) from this repository and save it in the project as `_sass/geovation-cayman.scss`.

3. Create or update `assets/css/style.scss` in the project. The two empty front-matter delimiters are required for Jekyll to generate the CSS:

   ```scss
   ---
   ---

   @import "jekyll-theme-cayman";
   @import "geovation-cayman";
   ```

4. Build or preview the project using its Jekyll setup, then publish it with GitHub Pages.

The stylesheet is copied into each project, not loaded from this site at runtime. To update a project later, copy a newer version and review its changes. The font stack uses Lato when available and system fonts otherwise.

## Per-page descriptions

Cayman supports `description` in page front matter, but the site description is only used when a page does not provide one. Add a short, specific description to each page:

```yaml
---
title: Address search
description: Search for addresses and retrieve their UPRNs.
---
```

The page description should describe the page, not repeat the project name. Keep it to one sentence.

## Project page menu

For a standard project menu, copy [cayman-default.html]({{ site.baseurl }}/assets/project-theme/cayman-default.html) into `_layouts/default.html` and [geovation-page-menu.html]({{ site.baseurl }}/assets/project-theme/geovation-page-menu.html) into `_includes/geovation-page-menu.html`.

Add navigation metadata to each page:

```yaml
---
title: Address search
nav_title: Addresses
nav_order: 2
published: true
description: Search for addresses and retrieve their UPRNs.
---
```

`nav_title` is optional and provides a shorter menu label. `nav_order` controls menu order. Set `nav_exclude: true` for a page that should not appear in the menu.

## Mermaid diagrams

Add Mermaid to `_includes/head-custom.html` and copy [geovation-mermaid.js]({{ site.baseurl }}/assets/project-theme/geovation-mermaid.js) into `assets/js/geovation-mermaid.js`:

```html
<script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>
<script src="{{ '/assets/js/geovation-mermaid.js' | relative_url }}"></script>
```

Then write diagrams as normal fenced `mermaid` blocks. The shared stylesheet gives the rendered diagram an integrated light panel and a matching Geovation palette.

## Writing pages

Use ordinary Markdown.

````markdown
## Find an address

Search using a `UPRN` or an address.

> Check the source-data licence before sharing results.

```python
print("Example lookup")
```

| Field | Description                      |
| ----- | -------------------------------- |
| UPRN  | Unique Property Reference Number |
````

The theme is a starting point for project documentation, not a complete application design system. Also check accessibility, security, and data-licensing needs before publishing.
