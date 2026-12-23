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
