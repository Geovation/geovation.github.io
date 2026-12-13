---
title: GB Names
summary: "Try live place-name search and use the lightweight client-side JavaScript library."
parent: Tools and guides
nav_order: 4
has_children: false
published: true
---

# GB Names

**GB name index** combines Ordnance Survey [OS Open Names](https://www.ordnancesurvey.co.uk/products/os-open-names) and [Overture Maps Places](https://overturemaps.org/) into one searchable index of place names across Great Britain.

It is built by the Geovation Tech Team for startups and developers who need an instant prototype for place search or place-name autocompletion without paying commercial geocoding fees or maintaining backend search servers. While it is a decent solution, it is designed to get you to a demonstrable point, for commercial application you should assess your data needs and user experience requirements first.

{% include repo_card.html
  repo="Geovation/gb-name-index"
  title="gb-name-index"
  tag="JavaScript & Python"
  license="MIT"
  docs_url="https://geovation.github.io/gb-name-index/"
  demo_url="https://geovation.github.io/gb-name-index/harness/"
  tests_url="https://github.com/Geovation/gb-name-index/actions/workflows/test.yml"
  description="Client-side Great Britain place-name search combining OS Open Names and Overture Places."
  details="The public index is for experimentation; plan suitable hosting and check OS and Overture attribution and licensing terms before production use."
%}

## Try a live place search

{% include place_search.html %}

## Why use GB name index?

- **Client-side search**: The demo loads a manifest and JSON shards from a public index on GitHub Pages, without an API key or application backend.
- **A starting point for your own app**: For production, choose appropriate hosting and assess its availability, capacity, costs, and data licensing.
- **Combined data sources**: Combines the authoritative geographic accuracy of OS Open Names with commercial and points-of-interest coverage from Overture Maps.
- **Lightweight client**: A small JavaScript library with fast prefix search, local caching, and category filtering.

## Quick links

- **Interactive search harness**: Test place queries live in the [GB name index search harness](https://geovation.github.io/gb-name-index/harness/).
- **Project documentation**: [geovation.github.io/gb-name-index](https://geovation.github.io/gb-name-index/)
- **GitHub repository**: [github.com/Geovation/gb-name-index](https://github.com/Geovation/gb-name-index)

## Installing the JavaScript library

Install a versioned client package directly from GitHub:

{% include code_snippet.html
  title="Install via npm"
  description="Install the client library from the Geovation GitHub repository tag."
  lang="bash"
  code="npm install @geovation/gb-name-index@github:Geovation/gb-name-index#v1.1.0"
%}

## JavaScript example: prefix place search

You can query the index directly from your web application or backend Node.js service:

{% capture gb_index_js %}
import { search, dataAttribution } from "@geovation/gb-name-index";

const results = await search("Clerkenwell", {
  previewLimit: 5
});

results.slice(0, 5).forEach(place => {
  console.log(`${place.name} (${place.region || place.source}) - [${place.longitude}, ${place.latitude}]`);
});

console.log(dataAttribution.osOpenNames, dataAttribution.overturePlaces);
{% endcapture %}
{% include code_snippet.html
  title="Query places in JavaScript"
  description="Search for GB places and retrieve normalized coordinates and administrative metadata."
  lang="javascript"
  code=gb_index_js
%}

## Typical use cases

1. **Map search bars**: Autocomplete place names and centre your [MapLibre GL basemap]({{ site.baseurl }}/basemaps/) on selected coordinates.
2. **Onboarding forms**: Help users pick their town, village, or locality without expensive geocoding API calls.
3. **Data cleansing**: Standardise rough location names against authoritative OS and Overture place records.
