---
title: Data licensing and launch
summary: "Move from developer sandboxes to pilot validation and commercial data licensing."
parent: Partner data
nav_order: 4
has_children: false
published: true
---

# Data licensing and launch

One of the most common questions founders ask is how data access evolves from early prototyping on the accelerator through to commercial launch.

Here is a practical look at the stages, what you can do at each step, and how we help you move between them.

## Data licensing progression

<figure class="diagram-figure" markdown="1">

```mermaid
flowchart LR
    accTitle: Data licensing progression
    accDescr: Move from prototyping with sample data and developer licences, through pilots and volume estimates, then arrange production APIs and partner terms before commercial launch.
    A[Stage 1: Prototyping] --> B[Stage 2: Validation & pilots]
    B --> F[Arrange production APIs & partner terms]
    F --> C[Stage 3: Commercial launch]
    A -.-> D[Sample data & developer licences]
    B -.-> E[Private beta & volume estimates]
```

<figcaption>Arrange production access and partner terms after validation and before commercial launch.</figcaption>
</figure>

## Stage 1: Exploration and prototyping

When building your initial proof of concept:

- **Sample areas on Ellipsis Drive**: Explore developer-licensed sample extracts across Ordnance Survey (OS) datasets and the HM Land Registry (HMLR) National Polygon Service.
- **OS Data Hub developer accounts**: Build against API endpoints using developer allowances and in non-production mode.
- **Open government data**: Datasets published under the Open Government Licence (OGL), such as HMLR Price Paid Data, Office for National Statistics (ONS) boundaries, and Defra open registers. These are completely free to use from day one.
- **What developer licenses cover**: Building prototypes, testing your architecture, and running internal trials. Developer licences are meant for experimentation, so you'll normally need a commercial agreement before selling or launching publicly.

{% include essential_reading.html
  title="State of Open Conference reflections"
  url="https://geovation.uk/insights/state-of-open-conference-reflections/"
  source="Geovation Insights"
  description="Key takeaways on open-source software, open government data, and building commercial startup products on public digital infrastructure."
%}

## Stage 2: Validation and pilots

When testing your product with initial design partners or cohort peers:

- **Estimate data volumes**: Measure how many API requests or tile loads your app triggers per user so you can forecast costs realistically.
- **Check how you use the data**: Look at whether you're displaying raw data or calculating new insights (like risk scores or summaries). That difference matters when you start talking about commercial terms.
- **Run it past us**: Bring your architecture and user journey to a tech clinic. We can help you spot any licensing hurdles before you start commercial talks.

## Stage 3: Commercial launch

Before taking your product to paying customers:

- **Ordnance Survey production**: Move from developer access to production OS Data Hub plans, or look into the [OS Partner Network](https://www.ordnancesurvey.co.uk/customers/businesses/find-a-business-partner) for commercial distribution agreements.
- **HM Land Registry live data**: Set up direct contracts for the live National Polygon Service and property registers through HMLR's commercial team.
- **Introductions**: We can connect founders to market development leads at OS so you're speaking with the right people from the start.

## Startup licensing decision guide

Founders ask which commercial route fits their business model. This can be difficult to answr, but here's a framework to help you prepare for commercial discussions.

### 1. Are you prototyping or operating a live service?

- **Prototyping & testing**: Stick to developer allowances on the OS Data Hub or sample extracts on Ellipsis Drive under exploration terms.
- **Live & commercial**: Before charging users or launching publicly outside private trials, arrange an appropriate production agreement.

### 2. How will customers consume the data?

- **Display only**: If users are viewing vector basemaps or visual overlays without exporting underlying records, standard API or tile plans may be all you need.
- **Derived insights**: Consider if you generate fresh metrics (for example, a flood risk index or solar score) where users can't extract or recreate the underlying OS or Land Registry geometries
- **Redistribution or data export**: If users can download tables, GeoJSON files, or reports containing raw attributes or geometry coordinates, that's redistribution and will need a specific commercial agreement.

### 3. Are you using address data?

- **Royal Mail royalties**: AddressBase and the OS Places API include Royal Mail Postcode Address File (PAF) data. Selling or sharing full postal addresses commercially usually incurs Royal Mail royalties alongside other licensing fees.
- **Open alternatives**: Open datasets like OS Open UPRN and OS Code-Point Open are free under the Open Government Licence

### 4. Which commercial route should you choose?

1. **Direct from Ordnance Survey**: Great if standard OS Data Hub API plans (such as OS Places or OS Vector Tiles) easily cover your monthly usage.
2. **Joining Partner Network**: If your core product redistributes OS data or embeds OS layers into industry software
3. **Buying through an existing partner**: Often the fastest route if you need data from an established geospatial data reseller.

### 5. Working with customer-supplied data

- If an enterprise client provides their own OS or Land Registry data extracts for you to work with, check whether their licence includes contractor or service-provider rights. If so, you may be able to work under their existing agreement for that specific project.

{: .note }

> **A quick heads-up**: These notes are based on what we see working well for startups day-to-day. They're here to help you get your head around the options before essential commercial discussions, rather than legal advice. Check the exact terms with OS and HMLR commercial teams before signing customer deals.
