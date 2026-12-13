---
title: ONS geographies and lookups
summary: "Statistical boundaries, postcode lookups, DuckDB tools, and proxy APIs."
parent: Tools and guides
nav_order: 3
has_children: false
published: true
---

# ONS geographies and postcode lookups

The [ONS Open Geography Portal](https://geoportal.statistics.gov.uk/) is a great source of free UK boundary files, statistical hierarchies, and postcode lookup tables under the Open Government Licence (OGL).

## Why ONS geographies are so useful

Once you map a postcode or coordinate to an ONS code, you instantly unlock:

- **Neighborhood context**: Link any property to its Lower Layer Super Output Area (LSOA) to pull in English Indices of Multiple Deprivation (IMD), local income estimates, and census metrics.
- **Fair aggregation**: Grouping data by postcodes can be misleading because postcode areas vary wildly in population. Statistical units such as Output Area (OA), LSOA, and Middle Layer Super Output Area (MSOA) are designed for consistent population comparisons (~1,500 people per LSOA).
- **Administrative lookups**: Determine council tax jurisdiction, Local Authority District (LAD), health authority, and parliamentary constituency from a single lookup.

## Geovation ONS lookup tools

Wrangling multi-gigabyte national postcode lookup tables can drag down early development. To get you up and running without setting up massive database dumps, we've built a few open-source shortcuts.

Also, if you need to search place names, towns, or localities rather than postcodes or UPRNs? Check out our [GB Names guide]({{ site.baseurl }}/gb-names/), which covers a client-side search library combining OS Open Names and Overture Places.

{% include repo_card.html
  repo="Geovation/catalyst-ons-geographies-db"
  license="MIT"
  title="catalyst-ons-geographies-db"
  tag="DuckDB"
  description="Builds and publishes a pre-indexed ons_postcodes.duckdb file for fast, zero-server SQL lookups in local development."
  details="Releases: downloadable .duckdb database files attached to GitHub releases for instant setup."
%}

{% include repo_card.html
  repo="Geovation/catalyst-ons-geographies-python"
  license="MIT"
  title="catalyst-ons-geographies-python"
  tag="Python"
  description="Lightweight Python package to query ONS statistical units from UK postcodes locally without network overhead."
%}

{% include repo_card.html
  repo="Geovation/catalyst-ons-geographies-azure"
  license="MIT"
  title="catalyst-ons-geographies-azure"
  tag="Azure Functions"
  description="Serverless proxy API that automatically appends ONS geography lookups onto address results from the OS Places API."
%}

{% include repo_card.html
  repo="Geovation/catalyst-ons-geographies-aws"
  license="MIT"
  title="catalyst-ons-geographies-aws"
  tag="AWS Lambda"
  description="Serverless AWS Lambda proxy function that appends ONS geography lookups to OS Places address results."
%}

{% include repo_card.html
  repo="Geovation/catalyst-deployment"
  license="MIT"
  title="catalyst-deployment"
  tag="Azure Bicep & AWS CloudFormation"
  description="1-Click cloud templates to deploy the ONS lookup proxy and DuckDB database into your own cloud account."
%}

Search the [Geovation GitHub organization](https://github.com/geovation) to explore all our latest tools and starter repositories.

## Quick startup one-liner: query ONS boundaries via curl

{% capture ons_boundary_curl %}
curl -fsSL 'https://services1.arcgis.com/ESMARspQHYMw9BZ9/arcgis/rest/services/Local_Authority_Districts_May_2024_Boundaries_UK_BFC/FeatureServer/0/query?where=1%3D1&outFields=LAD24CD,LAD24NM&returnGeometry=false&resultRecordCount=3&f=geojson' \
 | jq '.features[] | {code: .properties.LAD24CD, name: .properties.LAD24NM}'
{% endcapture %}
{% include code_snippet.html
  title="List Local Authority Districts"
  description="Retrieve and display the codes and names of three ONS council boundaries."
  lang="bash"
  code=ons_boundary_curl
%}

## Related datasets in Catalist

Explore related themes in the Catalist data directory:

- [Administrative Boundaries]({{ site.baseurl }}/catalist/Administrative%20Boundaries.html): Council, electoral, and statistical boundary datasets
- [Demographics]({{ site.baseurl }}/catalist/Demographics.html): Census, population, and deprivation indices
