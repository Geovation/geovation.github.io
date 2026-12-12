---
title: Choosing a basemap
summary: "Vector and raster basemap options, MapLibre GL, and self-hosting OS Open Zoomstack."
parent: Tools and guides
nav_order: 1
has_children: false
published: true
---

# Choosing a basemap

Your basemap gives a context to everything you plot on top of it. Picking between vector and raster tiles early on will save you refactoring headaches down the road.

<figure class="editorial-figure">
  <img src="https://geovation.uk/wp-content/smush-webp/2023/05/Richard-1024x1024.png.webp" alt="Three-dimensional map of buildings and property boundaries, with one property highlighted in gold." loading="lazy">
  <figcaption>A Geovation Tech Team map made with QGIS and Ordnance Survey data. <a href="https://geovation.uk/insights/mays-map-of-the-month/">See May's maps of the month</a>.</figcaption>
</figure>

## Vector tiles vs raster tiles

| Feature             | Vector tiles (recommended)                    | Raster tiles                      |
| :------------------ | :-------------------------------------------- | :-------------------------------- |
| **How it works**    | Images rendered client-side on the fly        | Pre-rendered image tiles          |
| **Styling**         | Customisable on the client                    | Fixed styling baked into images   |
| **Resolution**      | Sharp on all displays (Retina/4K)             | Can blur between zoom levels      |
| **Rotation/3D**     | Smooth 360° rotation, upright labels          | Flat bitmap rotation              |
| **Best suited for** | Interactive apps, dashboards, custom branding | Simple prototypes, legacy outputs |

{: .note }

> **Our advice:** Default to **vector tiles**. They let you customise your background so your own data takes centre stage.

## Your technology options

### OS Maps API (Ordnance Survey)

- Official Great Britain basemaps via [OS Data Hub](https://osdatahub.os.uk/) in vector tiles and Web Map Tile Service (WMTS) or ZXY raster tiles.
- Pre-built styles: Outdoor, Road, Light, and Night. The _Light_ style is ideal for letting custom data stand out.
- Available in Web Mercator (`EPSG:3857`) and British National Grid (`EPSG:27700`) coordinate systems.

{% include essential_reading.html
  title="GeoDataViz basemaps"
  url="https://docs.os.uk/more-than-maps/geographic-data-visualisation/geodataviz-assets/geodataviz-basemaps"
  source="OS More than Maps"
  description="Choose a basemap style that gives your data the right visual prominence, with OS colour palettes and styling resources."
%}

{% include essential_reading.html
  title="Creating a bespoke style for the OS NGD API - Tiles"
  url="https://docs.os.uk/more-than-maps/using-os-mapping-apis/creating-a-bespoke-style-for-the-os-ngd-api-tiles"
  source="OS More than Maps"
  description="A practical Maputnik walkthrough for customising OS NGD API - Tiles styles in Web Mercator."
%}

### MapLibre and open data

- Open-source vector map rendering for the web.
- Pair with OpenMapTiles, Protomaps, or open tile endpoints.
- No vendor lock-in, zero tracking, Mapbox style spec compatible. [maplibre.org](https://maplibre.org/).

For source layers to overlay or turn into your own tiles, [Overture Maps](https://overturemaps.org/) provides open buildings, places, and transportation data. Check the theme-specific licences and attribution before combining sources.

### Mapbox

- Commercial mapping with the Mapbox Studio editor.
- Generous free tier for prototypes, but pricing scales on monthly active users (MAUs).
- Reliable and easy to use

### Leaflet

- Lightweight (40KB) 2D library for raster tiles with community plugins for vector tiles. Great for prototypes and very quick to get started.

## Self-hosting OS Open Zoomstack

If you'd rather host your own vector basemap—avoiding third-party API limits, external dependencies, or tile fees, you can self-host Ordnance Survey's open basemap with guidance at our [catalyst-open-zoomstack](https://github.com/Geovation/catalyst-open-zoomstack) tool:

{% include repo_card.html
  repo="Geovation/catalyst-open-zoomstack"
  title="catalyst-open-zoomstack"
  tag="Shell & Python"
  description="Process nationwide OS Open Zoomstack Mapbox Tiles (.mbtiles) into static vector tiles or a single serverless PMTiles archive."
  details="Hosting: consider object storage such as Amazon S3 or Azure Blob Storage; assess capacity, availability, and costs for your use."
%}

### How to host Open Zoomstack

1. **Download Open Zoomstack**: Get the nationwide `.mbtiles` package free under the Open Government Licence (OGL) from the [OS Data Hub Downloads API](https://osdatahub.os.uk/downloads/open/OpenZoomstack).
2. **Convert tiles**: Clone [catalyst-open-zoomstack](https://github.com/Geovation/catalyst-open-zoomstack) and run the conversion script to generate either static XYZ vector tile folders or a single `.pmtiles` archive.
3. **Deploy to object storage**: Upload the tile files to Amazon S3, Azure Blob Storage, Cloudflare R2 with CORS headers enabled.
4. **Render with MapLibre**: Point your MapLibre GL style directly at your storage endpoint or use the client-side PMTiles plugin. Costs and operational needs depend on your traffic and hosting setup.

## Generating custom vector tiles

To build your own vector tiles from custom GeoJSON or spatial layers, you could use [tippecanoe](https://github.com/felt/tippecanoe):

First, check the source data's coordinate reference system, licence, and permitted use. Tippecanoe expects GeoJSON coordinates in WGS84 longitude and latitude. For other formats, use GDAL to convert and reproject them; check the transformation and accuracy needed for your data, especially when converting from British National Grid.

{% include code_snippet.html
  title="Generate PMTiles archive"
  description="Convert GeoJSON into a PMTiles archive up to zoom 14. Dense tiles may omit features; adjust the zoom and options for your data."
  lang="bash"
  code="tippecanoe -o parcels.pmtiles -z14 --drop-densest-as-needed input.geojson"
%}

For static hosting, Tippecanoe can instead write a new directory of XYZ tiles:

{% include code_snippet.html
  title="Generate a directory of vector tiles"
  description="Create a parcels layer from WGS84 GeoJSON; choose zoom levels and feature-dropping options for your data."
  lang="bash"
  code="tippecanoe -e tiles -l parcels -z14 --drop-densest-as-needed input.geojson"
%}

Publish the directory to static hosting and configure a vector source using a URL such as `https://example.com/tiles/{z}/{x}/{y}.pbf` and the `parcels` source layer in your map style. Check the output at different zoom levels: feature dropping and geometry simplification can change what appears. These tiles are for display, not a substitute for the complete source data.

For cross-origin access, configure CORS. Directory tiles are compressed by default; ensure the host serves compressed files with `Content-Encoding: gzip`. For PMTiles, use a compatible client and a host that supports HTTP range requests and appropriate CORS. An MBTiles file needs a compatible tile server or conversion before a browser can request individual tiles. Rebuild and republish static tiles when the data changes; frequently changing data may be better served dynamically.

## Quick startup code example: minimal MapLibre map

Install `maplibre-gl` in a JavaScript project with a bundler, and add an element with `id="map"` and an explicit height to your page. This example uses MapLibre's public demo style; see the [OS MapLibre guide](https://docs.os.uk/os-apis/accessing-os-apis/os-ngd-api-tiles/getting-started/libraries/maplibre-gl-js) for OS NGD tiles.

{% capture maplibre_js %}
import maplibregl from "maplibre-gl";
import "maplibre-gl/dist/maplibre-gl.css";

new maplibregl.Map({
  container: "map",
  style: "https://demotiles.maplibre.org/style.json",
  center: [-0.0984, 51.5246],
  zoom: 14,
});
{% endcapture %}
{% include code_snippet.html
  title="Minimal MapLibre GL map"
  description="Initialize an interactive map using MapLibre's demo style."
  lang="javascript"
  code=maplibre_js
%}

## Projections & styling resources

{% include essential_reading.html
  title="A guide to coordinate systems in Great Britain"
  url="https://docs.os.uk/more-than-maps/a-guide-to-coordinate-systems-in-great-britain"
  source="OS More than Maps"
  description="Understand British National Grid, GNSS coordinates, and transformations when combining or displaying location data."
%}

{% include essential_reading.html
  title="Effective basemaps"
  url="https://www.ordnancesurvey.co.uk/blog/effective-basemaps"
  source="Ordnance Survey blog"
  description="Practical advice on choosing and styling basemaps so your own data remains clear and legible."
%}

- Catalist listing of basemaps data: [Catalist: Basemaps & Terrain]({{ site.baseurl }}/catalist/Basemaps%20&%20Terrain.html)
