---
title: Desktop GIS and tools
summary: "QGIS quickstart and GDAL/OGR command-line tools for inspecting and converting spatial data."
parent: Tools and guides
nav_order: 5
has_children: false
published: true
---

# Desktop GIS and data tools

Before writing a line of code, desktop GIS tools like [QGIS](https://qgis.org/) and command-line utilities like GDAL/OGR are often the fastest way to explore spatial data.

## QGIS quickstart

[QGIS](https://qgis.org/) is the open-source industry standard desktop GIS.

- **Sanity check data:** Drag and drop GeoJSON, Shapefiles, or GeoPackages to verify real-world alignment.
- **Inspect schemas:** Review column names and data types.
- **Reproject:** Convert layers between British National Grid (`EPSG:27700`) in metres and Web Mercator (`EPSG:3857`).

For data to immediately explore, [OS Open Data](https://osdatahub.os.uk/data/downloads/open) downloads offer a quick place to get started.

Also, [Geofabrik's UK OpenStreetMap downloads](https://download.geofabrik.de/europe/united-kingdom.html) link to national PBF data and smaller regional extracts, with GIS-ready formats where available. Check ODbL licensing and attribution requirements.

For a small selection of features rather than a whole extract, use [Overpass Turbo](https://overpass-turbo.eu/) to query OpenStreetMap tags in a local area and export GeoJSON to inspect in QGIS. Use regional extracts instead of the public query service for large bulk downloads.

## Sample command-line one-liners

{% include code_snippet.html
  title="Convert Shapefile to GeoPackage"
  description="Convert a legacy Shapefile into a modern single-file SQLite GeoPackage container."
  lang="bash"
  code="ogr2ogr -f GPKG output.gpkg input.shp"
%}

{% include code_snippet.html
  title="Reproject British National Grid to WGS84 GeoJSON"
  description="Convert an EPSG:27700 GeoPackage layer into WGS84 (EPSG:4326) GeoJSON for web apps."
  lang="bash"
  code="ogr2ogr -f GeoJSON -s_srs EPSG:27700 -t_srs EPSG:4326 web_data.geojson input.gpkg my_layer"
%}

{% include code_snippet.html
  title="Inspect spatial metadata and CRS"
  description="Print layer summary, feature count, geometry type, and coordinate reference system without loading all rows."
  lang="bash"
  code="ogrinfo -so input.gpkg my_layer"
%}

{% include code_snippet.html
  title="Stream spatial file into PostGIS"
  description="Load a GeoJSON file into a new PostGIS table. Set PGPASSWORD in your environment if your database needs a password."
  lang="bash"
  code="ogr2ogr -f PostgreSQL 'PG:host=db.example.com dbname=mydb user=myuser' input.geojson -nln my_table"
%}

## Need help with data prep?

Stuck converting awkward formats or designing a data pipeline into PostGIS? [Book a 30-minute tech clinic]({{ site.baseurl }}/working-with-tech-team/) with us.
