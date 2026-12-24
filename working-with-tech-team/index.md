---
title: Working with the tech team
portal_summary: "Work with the tech team securely, book a clinic, and get support from the Geovation community."
nav_order: 4
has_children: false
published: true
---

# Working with the Geovation tech team

Find out how to work with our developers and data specialists. What we can help with and what to expect from a clinic or collaboration.

For practical guidance on data, architecture, and security, see the [startup tech handbook]({{ site.baseurl }}/handbook/).

[Book a 30-minute tech clinic](https://outlook.office.com/book/TechClinics@OrdnanceSurvey.onmicrosoft.com/?ismsaljsauthenabled){: .btn .btn-primary }

## How we work

### Good faith, confidence, and community

We work with founders in good faith and in confidence and do our best to protect the information you share with us. Let us know if something is particularly sensitive or if you have concerns about sharing it.

Geovation is an open ecosystem that often celebrates each other's achievements, and shares learnings together. We can introduce you to other members of the community when that's helpful. We can discuss what you're comfortable sharing before making an introduction.

<figure class="editorial-figure">
  <img src="https://geovation.uk/wp-content/smush-webp/2023/06/20230615_173052-scaled.jpg.webp" alt="A glass globe trophy for the 2023 Geospatial Innovation Awards." loading="lazy">
  <figcaption>Celebrating geospatial innovation: <a href="https://geovation.uk/insights/introducing-our-award-winners/">meet the 2023 award winners</a>.</figcaption>
</figure>

### Tech clinics

Tech clinics are free 30-minute 1:1 sessions with someone on the team. They're an informal sounding board for whatever you're wrestling with right now:

- **Any developer**: Best availability. Pick this when you want a quick second opinion or need to get unstuck.
- **Specific developer**: Pick an individual if you're following up on an ongoing thread or want specialist input.

What founders bring:

- A specific data or tech question or roadblock
- A user workflow or architecture sketch
- A prototype or code repo to walk through

What founders leave with:

- Shortcuts to the right datasets from our partners
- Straight answers on technical feasibility and spatial architecture
- Clear next steps, plus pointers to relevant open-source tools or contacts

### Collaborative proofs of concept

Beyond one-off clinics, we work with cohort startups on short, focused proofs of concept.

These are collaborative experiments to tackle an innovative technical question—like joining unexpected datasets, testing new spatial APIs, or prototyping a tricky data pipeline. We can use our [example workflows]({{ site.baseurl }}/patterns/) as practical starting points.

Start with a question and an outcome you can observe, then choose the smallest useful experiment. Apply security and assurance principles from the first build, including secure-by-design decisions, secure development practices, and secure operation. Our guide to [testing your startup idea]({{ site.baseurl }}/testing-your-idea/) covers customer research, prototypes, and deciding what to test.

Working together gives you a working prototype with less risk, and gives us real-world insight into where location data tools need to evolve. If you have an idea for a POC, bring it to a clinic.

{% include essential_reading.html
  title="Tech Series: Bad ideas can still be valid"
  url="https://geovation.uk/insights/tech-series-bad-ideas-can-still-be-valid/"
  source="Geovation Tech Series"
  description="Why early-stage assumptions, rough prototypes, and seemingly flawed starting points often uncover genuine market needs and workable technical pivots."
%}

### Independent and technology-agnostic

We don't sell software and we don't have repeat sales targets. Whether an open-source library, an off-the-shelf API, or a simple flat file is the right answer, that's what we'll point you toward. Our goal is to help you build something that works, makes sense, and won't cost a fortune to run.

## What we help with

- **OS and HMLR shortcuts**: Quickly identifying the right datasets across Ordnance Survey and HM Land Registry.
- **Geospatial learning curves**: Flattening steep learning curves around coordinate reference systems, spatial indexes, and topological networks.
- **Spatial databases**: Schema design, performance, coordinate transformations, and spatial queries in PostGIS and DuckDB.
- **Web maps and basemaps**: Wiring up web technologies or vector tiles in your frontend.
- **API integration**: Working with OS APIs, handling rate limits, and caching strategies.
- **Cloud & hosting**: Deployment advice for AWS, Azure, and Docker setups.
- **Industry connections**: Introducing founders to technical leads and domain specialists inside OS, Land Registry, and government departments.

{% include essential_reading.html
  title="Blue Light Maps: a geotech startup story"
  url="https://geovation.uk/insights/blue-light-maps-a-geotech-startup-story/"
  source="Geovation blog"
  description="Discover how a startup uses routing and location data to help emergency responders navigate road restrictions."
%}

## Technologies we know and love

Come to us with questions on any of these:

### Geospatial

- **[PostgreSQL](https://www.postgresql.org/docs/current/) / [PostGIS](https://postgis.net/documentation/)**: Spatial schemas, indexing, and spatial queries.
- **[QGIS](https://qgis.org/)**: Data sanity checks, inspecting geometries, prototyping styles, and testing Web Map Service (WMS) and Web Feature Service (WFS) feeds.
- **[DuckDB](https://duckdb.org/docs/stable/extensions/spatial/overview)**: Fast, in-process spatial SQL on local GeoJSON, Shapefiles, and Parquet.
- **[Vector tiles](https://mapbox.github.io/vector-tile-spec/)**: High-performance client-side map rendering and serverless [PMTiles archives](https://docs.protomaps.com/pmtiles/).
- **MapLibre ([GL JS](https://maplibre.org/maplibre-gl-js/docs/) / [Native](https://maplibre.org/maplibre-native/docs/book/))**: Open-source vector mapping for web and mobile.
- **[GeoPandas](https://geopandas.org/en/stable/)**: Python spatial data wrangling, joins, and analysis.
- **[GeoDjango](https://docs.djangoproject.com/en/stable/ref/contrib/gis/)**: Spatial web apps
- **[GDAL / OGR (Geospatial Data Abstraction Library)](https://gdal.org/en/stable/)**: Command-line format conversion, reprojection, and clipping.

### Underlying tech

- **[Node.js](https://nodejs.org/en/learn/) & [TypeScript](https://www.typescriptlang.org/docs/)**: REST and GraphQL APIs, frontend apps ([React](https://react.dev/), [Vue](https://vuejs.org/guide/introduction.html), [Next.js](https://nextjs.org/docs)), and [Turf.js](https://turfjs.org/docs/).
- **[Python](https://www.python.org/doc/)**: APIs with [FastAPI](https://fastapi.tiangolo.com/), [Flask](https://flask.palletsprojects.com/en/stable/), or [Django](https://docs.djangoproject.com/en/stable/), plus automated data pipelines.
- **[SQL & relational modeling](https://www.postgresql.org/docs/current/ddl.html)**: Clean data schemas and indexing.
- **Cloud hosting**: Practical architectures on [AWS](https://aws.amazon.com/architecture/) and [Azure](https://learn.microsoft.com/en-us/azure/architecture/).

## Getting the most from your clinic

You don't need a polished pitch deck—rough and honest is much better. Before jumping on the call, take five minutes to consider:

1. **What outcome are you aiming for?** What specific user action or calculation should work by the end of the week?
2. **What have you already built or tried?** Share the current code, API calls, or queries you've tested.
3. **What is your current tech stack?** Language, framework, database, and cloud platform.
4. **What specifically is failing or blocking you?** An unexpected error code, incorrect property matches, slow spatial queries, or API pricing uncertainty.
5. **What would a successful outcome look like?** A validated database schema, an unblocked API integration, or an agreed architectural direction.

{: .note }

> **How we help**: Think of us as technical sounding boards and co-pilots rather than an outsourced dev agency. We review code, answer data queries, help debug gnarly problems, and build proofs of concept alongside you.

## Where to find us

- **In person**: At the [Geovation Hub](https://geovation.uk/) in Sutton Yard, Clerkenwell, London.
- **Online**: Book via our [tech clinics calendar](https://outlook.office.com/book/TechClinics@OrdnanceSurvey.onmicrosoft.com/?ismsaljsauthenabled) or catch us in the Geovation Slack.
