---
title: Ordnance Survey
summary: "OS NGD, APIs, More than Maps, and sample data for location-based products."
parent: Partner data
nav_order: 1
has_children: false
published: true
---

# Ordnance Survey data and documentation

Ordnance Survey (OS) is Great Britain's national mapping agency, established over 230 years ago. OS maintains the authoritative geographic data for the country, supporting national infrastructure, public services, and commercial innovation.

## The OS NGD in numbers

The National Geographic Database (OS NGD) is the central spatial data platform for Great Britain:

- **9 themes**: Address, Buildings, Land, Land Use, Transport Features, Transport Network, Transport RAMI (Routing and Asset Management Information), Structures, Water Features, Water Network, Analytical & Statistical Units, and Geographical Names
- **13 collections**: Grouping related features across Great Britain and surrounding islands
- **75+ feature types**: From individual building parts and site access points to pavement networks and tidal boundaries
- **600+ million features**: Continuously maintained with persistent identifiers: Unique Property Reference Numbers (UPRNs), Unique Street Reference Numbers (USRNs), and Ordnance Survey Identifiers (OSIDs)

{% include essential_reading.html
  title="Data and product viewers"
  url="https://docs.os.uk/more-than-maps/data-demonstrators/data-product-viewers"
  source="OS More than Maps"
  description="Explore OS NGD and OS MasterMap data in interactive viewers before choosing the layers you need."
%}

## Accessing OS NGD via the OS Data Hub

All OS data is accessed through the [OS Data Hub](https://osdatahub.os.uk/). There are multiple ways to consume NGD data:

- **OS NGD API - Features**: Vector features returned as GeoJSON via an Open Geospatial Consortium (OGC) API - Features standard. Query by bounding box (`bbox`), geometry intersection, or Common Query Language (CQL) filter. Web Feature Service (WFS) enabled for desktop GIS.
- **OS NGD API - Tiles**: Vector tiles for client-side rendering in web maping such as MapLibre GL, Mapbox, or desktop software such as QGIS.
- **OS Select + Build**: Create custom data packages filtered down to specific feature types and geographic areas. Generates flat files for local database ingestion and storage efficiency.

{% include essential_reading.html
  title="Data management and OS Data Hub"
  url="https://docs.os.uk/more-than-maps/data-in-action/customer-best-practice/data-management-and-os-data-hub"
  source="OS More than Maps"
  description="Plan access, data packages, updates, and API projects as your team starts using OS data."
%}

## Other essential APIs

- **OS Vector Tile API**: Multi-zoom basemaps in Web Mercator (`EPSG:3857`) and British National Grid (`EPSG:27700`).
- **OS Places API**: Address and postcode lookup matching against AddressBase Premium and Royal Mail Postcode Address File (PAF) data.
- **OS Downloads API**: Automated downloads of open and premium data.
- **More than maps**: Invaluable OS guides on coordinate reference systems, address matching, and routing algorithms at [docs.os.uk/more-than-maps](https://docs.os.uk/more-than-maps).

## Ellipsis Drive sample data

So you can experiment with real data before committing to production, we host sample extracts on [Ellipsis Drive](https://ellipsis-drive.com/):

- **20 15km x 15km grids**: Rich OS data extracts covering England, Scotland, and Wales across urban, suburban, rural, and coastal landscapes.
- **HM Land Registry National Polygon Service**: Legal boundary parcels across England and Wales.
- **Geovation Exploration Licence (GEL)**: A developer licence that lets all community members explore and prototype for free.
- **Access**: Drop the Tech Team a message to get an invite and have an initial data clinic.

### APIs versus bulk address data

- **OS Places API**: Zero local database overhead and always queries the latest release. Perfect for web search inputs, checkout autocomplete, and on-demand validation.
- **Bulk AddressBase downloads**: Ingesting AddressBase into your own PostgreSQL/PostGIS database eliminates API latency and per-request costs when batch-processing millions of records. The trade-off is that you'll need to handle monthly change-only updates (COU) and manage database indexing yourself.

{% include essential_reading.html
  title="Which address product should I use?"
  url="https://docs.os.uk/more-than-maps/using-addressing/which-address-product-should-i-use"
  source="OS More than Maps"
  description="Compare OS address products and the Places API by coverage, attributes, and update frequency."
%}

{% include essential_reading.html
  title="OS NGD Address"
  url="https://docs.os.uk/more-than-maps/data-demonstrators/addressing-and-location-demonstrators/os-ngd-address/os-ngd-address"
  source="OS More than Maps"
  description="Explore the OS NGD Address theme, its feature types, formats, and links to other datasets through UPRNs."
%}

## Quick startup one-liners for OS APIs

Set `OS_API_KEY` in your shell to a key from [OS Data Hub](https://osdatahub.os.uk/). These examples also need `curl` and `jq`; the key must have access to the relevant APIs.

{% capture postcode_curl %}
curl -fsSG 'https://api.os.uk/search/places/v1/postcode' \
  --data-urlencode 'postcode=EC1V1JN' --data-urlencode "key=$OS_API_KEY" \
  | jq '.results[0].DPA.ADDRESS'
{% endcapture %}
{% include code_snippet.html
  title="1. Search address by postcode (OS Places API)"
  description="Query address records and definitive UPRNs for a UK postcode."
  lang="bash"
  code=postcode_curl
%}

{% capture nearest_curl %}
curl -fsSG 'https://api.os.uk/search/places/v1/nearest' \
  --data-urlencode 'point=532000,182000' --data-urlencode 'radius=50' \
  --data-urlencode "key=$OS_API_KEY" | jq '.results[] | .DPA | {address: .ADDRESS, uprn: .UPRN}'
{% endcapture %}
{% include code_snippet.html
  title="2. Reverse geocode nearest address"
  description="Find addresses and UPRNs within 50m of a British National Grid easting and northing."
  lang="bash"
  code=nearest_curl
%}

{% capture building_curl %}
curl -fsSG 'https://api.os.uk/features/ngd/ofa/v1/collections/bld-fts-buildingpart-2/items' \
  --data-urlencode 'bbox=-0.100,51.520,-0.095,51.525' --data-urlencode 'limit=5' \
  --data-urlencode "key=$OS_API_KEY" | jq '.features[].properties'
{% endcapture %}
{% include code_snippet.html
  title="3. Query building features in a bounding box"
  description="Fetch building parts inside a WGS84 bounding box from the OS NGD Features API."
  lang="bash"
  code=building_curl
%}

## Need help integrating OS data?

Have questions on OS NGD queries or API integration? [Book a 30-minute tech clinic]({{ site.baseurl }}/working-with-tech-team/) with us.
