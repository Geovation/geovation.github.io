---
title: Startup tech handbook
portal_summary: "Practical guidance for startup founders on data access, technical foundations, architecture, and security."
nav_order: 3
has_children: false
published: true
---

# Startup tech handbook

Practical guidance for founders: finding and using data, choosing your foundations, and building, securing, and maintaining your product.

{: .note }

> Need help? [Book a 30-minute tech clinic](https://outlook.office.com/book/TechClinics@OrdnanceSurvey.onmicrosoft.com/?ismsaljsauthenabled).

## Key links

| Resource                  | Purpose                                          | Link                                                                                                             |
| :------------------------ | :----------------------------------------------- | :--------------------------------------------------------------------------------------------------------------- |
| **Tech clinics**          | 30-min 1:1 with Geovation developers             | [Book a clinic](https://outlook.office.com/book/TechClinics@OrdnanceSurvey.onmicrosoft.com/?ismsaljsauthenabled) |
| **Ellipsis Drive**        | Sample OS data & HMLR boundary parcels           | [Ellipsis Drive](https://ellipsis-drive.com/)                                                                    |
| **OS Data Hub**           | Portal for OS open and premium data APIs         | [osdatahub.os.uk](https://osdatahub.os.uk/)                                                                      |
| **OS documentation**      | Official technical documentation                 | [docs.os.uk/welcome](https://docs.os.uk/welcome)                                                                 |
| **OS NGD**                | National Geographic Database specifications      | [docs.os.uk/osngd](https://docs.os.uk/osngd)                                                                     |
| **OS NGD data viewer**    | Map viewer for NGD layers & schemas              | [ArcGIS NGD viewer](https://experience.arcgis.com/experience/88055eb5644e4d7aac88479c3f3e0a42/)                  |
| **More than maps**        | Essential geospatial tech and data guides        | [docs.os.uk/more-than-maps](https://docs.os.uk/more-than-maps)                                                   |
| **HM Land Registry**      | Land Registry data portal                        | [use-land-property-data.service.gov.uk](https://use-land-property-data.service.gov.uk/)                          |
| **Earth Observation Hub** | Satellite imagery and APIs (NERC & SAC)          | [eodatahub.org.uk](https://eodatahub.org.uk/)                                                                    |
| **National Data Library** | Government data portal including Defra registers | [data.gov.uk](https://www.data.gov.uk/)                                                                          |
| **Code examples labs**    | Sample scripts for OS NGD and spatial APIs       | [Geovation GitHub](https://github.com/Geovation/code_examples_labs)                                              |
| **Catalist**              | Directory of 100+ geospatial & property datasets | [Catalist directory]({{ site.baseurl }}/catalist/)                                                               |
| **Startup glossary**      | Plain-English geospatial & property definitions  | [Startup glossary]({{ site.baseurl }}/glossary/)                                                                 |

## 1. Working with the tech team

For tech clinics, collaborative projects, and what to expect when sharing your ideas with us, see [working with the tech team]({{ site.baseurl }}/working-with-tech-team/).

Before building, use [testing your startup idea]({{ site.baseurl }}/testing-your-idea/) to identify a customer need, challenge assumptions, and choose a focused experiment.

{% include essential_reading.html
  title="Tech Team x PropEco"
  url="https://geovation.uk/insights/tech-team-x-propeco/"
  source="Geovation Tech Team blog"
  description="See how the team worked with PropEco to connect property and climate data."
%}

## 2. Core data access

### Ellipsis Drive

Used for data discovery and testing sample areas under developer licences:

- **20 15km x 15km grids**: High-density Ordnance Survey (OS) data extracts across England, Scotland, and Wales.
- **HM Land Registry (HMLR) National Polygon Service**: Registered title boundary parcels.
- **Geovation Exploration Licence (GEL)**: A developer licence that lets community members explore and prototype with partner data for free.
- **Prototyping first**: These extracts are for building and testing your MVP. When you're ready for production, you'll connect directly to the [OS Data Hub](https://osdatahub.os.uk/) or a partner reseller.
- Drop the Tech Team a line for OS sample access; reach out to **Caroline** and the Tech Team for HMLR polygon access.

### Partners & portals

- [OS Data Hub](https://osdatahub.os.uk/): Access Vector Tiles, Features, Places, and Downloads APIs from Ordnance Survey
- [OS More than Maps](https://docs.os.uk/more-than-maps): Invaluable guides on coordinate reference systems, address matching, and routing
- [HMLR Land and Property Data](https://use-land-property-data.service.gov.uk/): Access boundary polygons and Price Paid Data from HM Land Registry
- [Earth Observation Data Hub](https://eodatahub.org.uk/): Satellite optical and radar imagery from NERC and Satellite Applications Catapult
- [National Data Library (data.gov.uk)](https://data.gov.uk/): Government open datasets including Defra flood and environmental registers
- [Geovation Code Examples Labs](https://github.com/Geovation/code_examples_labs): Practical starter scripts for partner APIs

## 3. Tech foundations checklist

1. **Basemap**: Default to vector tiles for web apps. See our [basemaps guide]({{ site.baseurl }}/basemaps/).
2. **Database**: Consider PostgreSQL and PostGIS if they suit your team's skills and needs. Store data in British National Grid (`EPSG:27700`) in metres for UK area and distance calculations, or WGS84 (`EPSG:4326`) and Web Mercator (`EPSG:3857`) for web maps.
3. **Cloud credits**: Chat with us about AWS Activate and Microsoft for Startups partner perks.

### Own your essential accounts

Set up the accounts your business needs, and make sure the business retains access when a contractor or team member leaves:

- **Source code and hosting**: Keep repositories, cloud services, and billing under accounts your organisation controls. Invite collaborators with only the access they need and review access regularly.
- **Domain and communications**: Keep control of your domain registrar, DNS, and business email; record renewal dates and recovery contacts.
- **Access and recovery**: Use multi-factor authentication and a shared password manager. Keep recovery methods accessible to trusted owners, without sharing individual logins.
- **Data and operations**: Know where your data lives, who can access it, and how to restore a backup. Check expected hosting costs, usage limits, and data licences before launch.
- **Handover**: Document how to deploy, recover, and maintain the service, and agree how code, accounts, and data will be handed over when working with suppliers.

## 4. Architecture and stack choices

Common trade-offs we talk through in technical clinics:

### Choose people over the "right" stack

Start with the technologies you know best, or those the people you can work with know and enjoy using. A capable, motivated team working in a familiar stack will often make more progress than a team learning a supposedly perfect one. Check that your choices meet your essential requirements, but don't let the search for the "right" stack hold you back.

### Get the foundations right

Spend time understanding your data model and how data and processes flow through your business. Sketch how information is created, linked, updated, and used, and test those assumptions with real examples. These foundations are more important than settling every implementation detail early.

Once you're comfortable with the model and workflows, choose a simple way to build them and improve it as you learn. Applications, services, and interfaces can be rebuilt; keep your data safe and plan migrations when you change them. Security and reliable backups matter from the start.

{% include essential_reading.html
  title="Tech Series: How to choose a good problem for your startup"
  url="https://geovation.uk/insights/tech-series-how-to-choose-a-good-problem-for-your-start-up/"
  source="Geovation Tech Series"
  description="A structured framework for evaluating market problem size, customer pain points, and data availability before committing engineering time."
%}

### Monolith vs serverless for early MVPs

Start with the simplest setup that works for your team. A single lightweight API service (such as Python with FastAPI or Node.js with Express) connected to a PostgreSQL/PostGIS database can be easier to build, test, and debug than a web of serverless functions. Add serverless tasks when they suit your needs, such as background jobs or spiky processing workloads.

### When to call APIs vs download bulk data

- **Use transactional APIs** (like OS Places or OS NGD Features) when users trigger individual lookups or map pans. It keeps local storage down and ensures data is always fresh.
- **Use bulk data downloads** (like HMLR Price Paid Data or ONS boundary GeoPackages) when you need to run spatial joins across thousands of properties, batch-geocode portfolio files, or calculate nationwide stats.

### Safely replacing or retiring legacy APIs

When simplifying or consolidating your backend:

1. **Reuse verified SQL**: Lift and shift your existing database queries rather than rewriting them from scratch.
2. **Preserve the response schema**: Keep field names and JSON structures identical so your frontend or mobile app doesn't skip a beat.
3. **Check data parity**: Compare outputs from the old and new endpoints side by side across a realistic sample of records.
4. **Disable before deleting**: Point traffic to the new service and temporarily turn off the old infrastructure for a few days to verify that nothing breaks.
5. **Clean up thoroughly**: Once you're confident, delete retired databases, serverless functions, and storage buckets so you're not paying for idle cloud resources.

{% include essential_reading.html
  title="Technical debt and software entropy"
  url="https://geovation.uk/insights/technical-debt-and-software-entropy/"
  source="Geovation Tech Series"
  description="Managing code and spatial data debt so early prototype speed doesn't compromise system reliability and long-term maintainability."
%}

## 5. AI-assisted development

AI coding assistants can speed up development, but clinics frequently uncover two common traps:

- **Interface bloat**: AI-generated frontends tend to show every available data field, badge, and chart at once. Keep screens focused on what users actually need to get their immediate job done.
- **Spatial query gotchas**: AI models often forget spatial indexes (`GIST`), mix up coordinate order (`lat, lon` versus `lon, lat`), or calculate distances in degrees (`EPSG:4326`) instead of metres (`EPSG:27700`). Review spatial queries carefully or bring them to a clinic so we can check your indexing.

## 6. Security and GitHub hygiene

- **Keep two organisation owners**: Make sure at least two co-founders or tech leads have Owner access on your GitHub org so you don't get locked out if someone is away.
- **Back up 2FA recovery codes**: Store recovery codes in your team password manager—phones get replaced, dropped, or lost more often than you'd think.
- **Lock down API keys**: Restrict production keys by domain referer or IP in the OS Data Hub and cloud dashboards so they can't be reused elsewhere if exposed.

## 7. Explore data

- **Give yourself time**: We could be biased but geospatial data provides some of the richest options for satisfying data exploration. Make sure you have time to explore the data.

<figure class="editorial-figure">
  <img src="https://geovation.uk/wp-content/smush-webp/2023/10/Picture1-edit.png.webp" alt="Calendar heatmap of average daily temperatures, highlighting current and proposed summer holiday periods." loading="lazy">
  <figcaption>Comparing possible summer holiday dates using Met Office HadUK-Grid and OS AddressBase data. <a href="https://geovation.uk/insights/when-should-the-summer-holidays-be/">Read the Tech Team's analysis</a>.</figcaption>
</figure>

{% include essential_reading.html
  title="When should the summer holidays be?"
  url="https://geovation.uk/insights/when-should-the-summer-holidays-be/"
  source="Geovation Tech Team blog"
  description="Explore how school locations and historical weather grids can be combined to compare possible holiday dates."
%}
