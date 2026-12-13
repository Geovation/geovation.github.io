---
title: Technical patterns
summary: "Reusable approaches to infrastructure, address enrichment, spatial filtering, scoring, and data-service migration."
portal_summary: "Starting blueprints for prototypes and proofs of concept: property pipelines, site screening, and catchments."
parent: Tools and guides
nav_order: 6
has_children: false
published: true
---

# Technical patterns

These patterns describe approaches to common web application and geospatial challenges. Each pattern can be adapted across different domains and datasets.

## 1. Basic web application architecture

**Problem**: You need a simple way for users to interact with your application, access data and use external services.

**Solution**: Serve a frontend to the user's browser and connect it to a backend API. The backend handles application logic, reads and writes data, and calls external services where needed.

<figure class="diagram-figure" markdown="1">

```mermaid
flowchart LR
    accTitle: Basic web application architecture
    accDescr: A user interacts with a frontend in their browser. The frontend exchanges requests and responses with a backend API, which accesses a database and external services.
    A[User] --> B[Frontend in browser]
    B <--> C[Backend API]
    C <--> D[(Database)]
    C <--> E[External APIs and data services]
```

<figcaption>A browser-based frontend communicates with a backend that manages data and external service access.</figcaption>
</figure>

### Why this pattern works

- **Clear responsibilities**: The frontend handles the interface; the backend handles validation, application logic and data access.
- **Protected credentials**: Keep secret API keys on the backend, not in browser code. Use authentication and authorisation where the application needs them.
- **Flexible data**: A database can store application records and, when needed, spatial data for queries.
- **Example**: A property search app sends an address to its backend, which looks up a location and returns results for the frontend to display on a map.

## 2. Address-driven enrichment

**Problem**: User input is free-form text (addresses, postcodes, place names) in multiple formats and varying quality. You need to resolve it to an authoritative location, then join contextual data from multiple sources without repeating messy string matching.

**Solution**: Normalise addresses to a standard reference identifier through a dedicated geocoding or address lookup service. Use that identifier as a clean foreign key to retrieve attributes from multiple downstream sources.

<figure class="diagram-figure" markdown="1">

```mermaid
flowchart LR
    accTitle: Address-driven enrichment
    accDescr: Resolve user input to a location identifier, retrieve geometry and contextual attributes, then combine them in a location record.
    A[Free-form user input] --> B[Address lookup service]
    B --> C[Standard location ID]
    C --> D[Boundary & geometry]
    C --> E[Attributes: Climate, risk]
    C --> F[Attributes: Regulations]
    C --> G[Attributes: Infrastructure]
    D & E & F & G --> H[Unified location record]
```

<figcaption>Resolve an address once, then use its identifier to bring related data together.</figcaption>
</figure>

### Why this pattern works

- **One resolution, many enrichments**: Normalise the address once; reuse the resolved ID for all downstream queries. No repeated fuzzy matching.
- **Data quality**: Address lookup services handle typos, abbreviations, and multiple format variations. Delegate standardisation rather than building it yourself.
- **Efficient joins**: After resolution, all subsequent lookups are integer/ID-based, not string-based.
- **Example**: Residential address → property boundaries + flood risk + local regulations; business location → zoning + accessibility + utility coverage; street segment → maintenance schedules + asset inventory.

{% include essential_reading.html
  title="Introduction to address matching"
  url="https://docs.os.uk/more-than-maps/using-addressing/an-introduction-to-address-matching"
  source="OS More than Maps"
  description="Learn why address matching matters and how reference data and UPRNs help link inconsistent address records."
%}

## 3. Multi-criteria asset scoring

**Problem**: You need to evaluate a large set of assets (properties, land parcels, locations) against multiple weighted criteria to rank or filter them.

**Solution**: Fetch all relevant attribute data for each asset, apply weighting rules, and generate a composite score. Use spatial queries to gather proximity and contextual attributes.

<figure class="diagram-figure" markdown="1">

```mermaid
flowchart LR
    accTitle: Multi-criteria asset scoring
    accDescr: Retrieve intrinsic, proximity, and regulatory attributes for each asset, apply a scoring function, and rank the results.
    A[Asset inventory] --> B[Attribute retrieval]
    B --> C[Intrinsic attributes]
    B --> D[Proximity & context data]
    B --> E[Regulatory constraints]
    C & D & E --> F[Scoring function]
    F --> G[Ranked asset list]
```

<figcaption>Combine asset, proximity, and regulatory attributes to produce a ranked list.</figcaption>
</figure>

### Why this pattern works

- **Separation of concerns**: Keep attribute fetching, weighting, and scoring as distinct stages.
- **Reproducible scoring**: Explicit weights and formulas are auditable and can be tuned without re-fetching data.
- **Spatial efficiency**: Query contextual data once per asset, then apply scoring logic in-process or in a database view.
- **Example**: Solar potential scoring (roof geometry + angle + cloud cover + local incentives), property valuation (location + size + condition + market trends).

## 4. Spatial eligibility filtering

**Problem**: Users or systems need to determine whether specific geographic areas meet complex, overlapping criteria defined by policy or business rules (grant eligibility, compliance zones, service coverage, etc.).

**Solution**: Build a rule engine that tests spatial membership and intersection. Users can click/select a geography and get instant eligibility results.

<figure class="diagram-figure" markdown="1">

```mermaid
flowchart LR
    accTitle: Spatial eligibility filtering
    accDescr: Evaluate a selected geography against zone rules, reference layers, and attribute thresholds, then explain its eligibility.
    A[User selects geography] --> B[Spatial rule engine]
    C[Eligibility criteria: Zone rules] --> B
    D[Reference layers: Boundaries, Designations] --> B
    E[Attributes: Thresholds, Exceptions] --> B
    B --> F[Matching rules & reasons]
    F --> G[Eligibility summary]
```

<figcaption>Evaluate a selected geography against rules and reference data, then explain the result.</figcaption>
</figure>

### Why this pattern works

- **Boundary-level clarity**: Spatial queries answer "does this area belong to that zone?" instantly, without reading policy documents.
- **Composable rules**: Each criterion can be a separate spatial query (`ST_Intersects`, `ST_Contains`, `ST_DWithin`), combined with AND/OR logic.
- **Audit trail**: The result shows which rules matched and why, supporting compliance and user confidence.
- **Example**: Grant scheme eligibility (intersection with Nitrate Vulnerable Zones, SSSIs, catchment areas), service coverage areas, zoning compliance.

## 5. Two-stage spatial filtering

**Problem**: Scanning large candidate datasets against many spatial constraints is computationally expensive. You need to eliminate obvious non-starters before running costly geometric operations.

**Solution**: First filter by bounding box or simple attribute rules (fast, coarse). Then run expensive spatial operations (`ST_Difference`, `ST_Intersection`, overlap detection) only on the shortlist.

<figure class="diagram-figure" markdown="1">

```mermaid
flowchart LR
    accTitle: Two-stage spatial filtering
    accDescr: Apply fast attribute exclusions to create a shortlist before running geometric operations and producing the final filtered set.
    A[Full candidate set] --> B[Attribute filter]
    B --> |fast exclusions| C[Shortlist]
    C --> D[Geometric operations]
    E[Hard constraints] --> B
    F[Soft criteria] --> D
    D --> G[Final filtered set]
```

<figcaption>Apply inexpensive filters before running geometric operations on the shortlist.</figcaption>
</figure>

### Why this pattern works

- **Performance**: Attribute filtering (indexed columns, bounding boxes) is orders of magnitude faster than polygon intersections.
- **Deterministic results**: Hard exclusions (simple rules, NO exceptions) are applied first; soft criteria (scoring, ranking) applied to remainders.
- **Cost control**: Geometric operations are expensive; running them only on qualified candidates keeps cloud costs predictable.
- **Example**: Site sourcing (exclude flood zones and protected areas, then calculate net developable area), supplier discovery (exclude by region, then check service boundaries), facility siting (exclude by distance to infrastructure, then optimise access routes).

## 6. Isochrone-based proximity analysis

**Problem**: Simple distance (radius) metrics don't match how people or resources actually move. Travel time, walking routes, and infrastructure barriers make straight-line distance misleading.

**Solution**: Generate travel-time polygons (isochrones) using real routing or connectivity data. Spatial joins against points-of-interest within the isochrone are more realistic than fixed-distance buffers.

<figure class="diagram-figure" markdown="1">

```mermaid
flowchart LR
    accTitle: Isochrone-based proximity analysis
    accDescr: Generate a travel-time polygon, join nearby points of interest, and calculate a weighted accessibility score.
    A[Asset location] --> B[Routing/connectivity engine]
    B --> C[Travel-time polygon]
    D[Points of interest inventory] --> E[Spatial join]
    C --> E
    E --> F[Weighted amenity/accessibility score]
```

<figcaption>Use a travel-time area and nearby points of interest to assess accessibility.</figcaption>
</figure>

### Why this pattern works

- **Real-world accuracy**: Rivers, railways, and road networks create barriers that radial buffers ignore.
- **Transparent methodology**: Travel time is a clear, understandable metric; easier to explain than algorithmic distance weighting.
- **Spatial counting**: Once the isochrone is generated, counting or ranking intersecting features is straightforward and reproducible.
- **Example**: Retail catchment analysis (walking time to stores), access to public services (transit time to hospitals), neighbourhood amenity scoring (accessible parks and schools).

<figure class="editorial-figure">
  <img src="https://geovation.uk/wp-content/smush-webp/2023/08/image-7.png.webp" alt="Map comparing road and rail routes between Rannoch and Bridge of Orchy stations in Scotland." loading="lazy">
  <figcaption>Comparing road and rail routes between Rannoch and Bridge of Orchy. The analysis used Ordnance Survey road and station data and a railway dataset derived from OS Open data. <a href="https://geovation.uk/insights/trains-pains-and-automobiles/">See the Tech Team's routing analysis</a>.</figcaption>
</figure>

{% include essential_reading.html
  title="Trains, pains and automobiles"
  url="https://geovation.uk/insights/trains-pains-and-automobiles/"
  source="Geovation Tech Team blog"
  description="See how the team used PostGIS and pgRouting to compare road and rail routes between stations."
%}

## 7. Database-driven legacy service migration

**Problem**: You have working legacy systems (older APIs, distributed services, or custom microservices) that handle complex business logic. Rewriting them from scratch is risky and expensive. You need to migrate to a cleaner architecture without breaking clients.

**Solution**: Build a new backend service around your proven database schema and queries. Keep the SQL logic intact; wrap it in a modern API layer. Test both endpoints side-by-side, then switch traffic incrementally.

<figure class="diagram-figure" markdown="1">

```mermaid
flowchart LR
    accTitle: Database-driven legacy service migration
    accDescr: Move clients from legacy services to a new API that uses the same database and response schema.
    A[Clients] --> B[New unified API service]
    A -.-> C[Legacy services]
    B --> D[(Database)]
    C -.-> D
    B --> |same response schema| E[Zero client changes]
```

<figcaption>Move clients to a new API while retaining the existing database and response schema.</figcaption>
</figure>

### Why this pattern works

- **Database-first preservation**: Your SQL views, stored procedures, and query logic are proven and battle-tested. Keep them; don't rewrite.
- **API schema parity**: Matching response structure and field names exactly means frontend clients need zero changes, reducing deployment risk.
- **Phased cutover**: Run both endpoints concurrently, verify data parity on identical records, then redirect traffic gradually.
- **Decommission confidently**: Once traffic is stable on the new service, remove old infrastructure (virtual machines, storage, serverless routes) cleanly.
- **Example**: Consolidating separate microservices (address resolution, geocoding, boundary queries) into a single backend; migrating from custom Flask/FastAPI apps to a managed platform; retiring legacy EC2 instances in favour of containerised services.
