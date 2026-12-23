---
title: HM Land Registry
summary: "Title boundaries, ownership information, UPRN links, and property transaction data."
parent: Partner data
nav_order: 2
has_children: false
published: true
---

# HM Land Registry data and property intelligence

HM Land Registry (HMLR) tracks land and property ownership across England and Wales. You can explore their public data portal at [use-land-property-data.service.gov.uk](https://use-land-property-data.service.gov.uk/).

## Core HMLR datasets

### National Polygon Service (NPS)

- The official boundary outlines for registered freehold and leasehold titles.
- We host data on [Ellipsis Drive](https://ellipsis-drive.com/) under developer licences so you can test them out.
- Drop **Caroline** or the Tech Team a message to get access.

### Title descriptor and UPRN lookup

- Links title numbers directly to Unique Property Reference Numbers (UPRNs) and physical addresses.
- **UPRN as a spine**: Make the UPRN your primary identifier across property tables. It lets you connect titles, Ordnance Survey (OS) NGD addresses, Energy Performance Certificate (EPC) ratings, and other records without having to wrestle with fuzzy address matching.

For energy-efficiency enrichment, the government's [energy performance of buildings data service](https://get-energy-performance-data.communities.gov.uk/) provides EPC and Display Energy Certificate bulk downloads and an API for England and Wales; registration is required. For planning context in England, use the [MHCLG Planning Data Platform](https://www.planning.data.gov.uk/) to explore conservation areas, listed buildings, and brownfield land through its map, downloads, or API.

### Price Paid Data (PPD)

- An open dataset tracking residential property sales in England and Wales since 1995.
- Free under the Open Government Licence (OGL) and updated monthly.
- Since 28 August 2026, separate monthly lookup tables link transaction identifiers to UPRNs and INSPIRE IDs for newly published records, not previously published data. Download the [UPRN lookup](https://www.gov.uk/government/statistical-data-sets/transaction-unique-identifier-and-uprn-look-up-table-dataset) and check its attribution and licensing conditions.

{% include essential_reading.html
  title="HM Land Registry to provide property identifiers for Price Paid Data"
  url="https://www.gov.uk/government/news/hm-land-registry-to-provide-property-identifiers-for-price-paid-data-from-28-august"
  source="HM Land Registry"
  description="The announcement explains the UPRN and INSPIRE ID lookup tables and their intended uses."
%}

## INSPIRE Index Polygons

The INSPIRE Index Polygons dataset gives you indicative boundary outlines for registered freehold properties across England and Wales. It was originally published to meet the European INSPIRE Directive and is free to use under the Open Government Licence (OGL).

- **Freehold only**: Covers over 28 million registered freehold properties, but leaves out leaseholds (which you'll find in the [National Polygon Service](#national-polygon-service-nps)).
- **Light on attributes**: Polygons include an `INSPIREID` (National Cadastral Reference) and the boundary geometry, but **no** title numbers, owner names, or addresses.
- **Coverage and updates**: Updated monthly and organised by Local Authority district.
- **When to use**: Great for showing parcel boundaries on a map in open-data or early-stage prototypes where you don't need full title ownership or leasehold records.

### Access and links

- **Bulk download**: Download GML or ESRI Shapefiles by Local Authority district on the [HMLR Use Land and Property Data portal](https://use-land-property-data.service.gov.uk/datasets/inspire/download).
- **Documentation**: [GOV.UK INSPIRE Index Polygons guidance and technical specification](https://www.gov.uk/guidance/inspire-index-polygons-spatial-data).
- **Web Map Service (WMS)**: Connect directly in QGIS or web maps using the [HMLR INSPIRE View Service](https://www.gov.uk/guidance/inspire-index-polygons-spatial-data#accessing-the-inspire-view-service-wms) (GetCapabilities endpoint: `https://inspire.landregistry.gov.uk/inspire/ows?service=WMS&request=getcapabilities`).

## Quick startup examples for HMLR data

Download the latest monthly file first. It contains additions, changes, and deletions, not a complete snapshot of all sales. Check HM Land Registry's [conditions for using the data](https://www.gov.uk/government/statistical-data-sets/price-paid-data-downloads#using-or-publishing-our-price-paid-data) before using or publishing it.

{% include code_snippet.html
  title="1. Download monthly Price Paid Data"
  description="Save the latest monthly CSV to a local file."
  lang="bash"
  code="curl -fL 'https://price-paid-data.publicdata.landregistry.gov.uk/pp-monthly-update-new-version.csv' -o pp-monthly.csv"
%}

{% capture price_paid_python %}
import csv

with open("pp-monthly.csv", newline="", encoding="utf-8") as file:
    for row in csv.reader(file):
        if row[3].split(" ")[0] == "CM15":
            print(row[1], row[2], row[3], row[15])
{% endcapture %}
{% include code_snippet.html
  title="2. Find updates for a postcode district"
  description="Use Python to print price, date, postcode, and change type for CM15. The source CSV has no header row."
  lang="python"
  code=price_paid_python
%}

## Combining HMLR and OS data

An example prototype flow:

1. **OS Places API**: Resolve user address input to a definitive `UPRN`.
2. **HMLR UPRN lookup**: Retrieve the title number.
3. **HMLR National Polygon Service**: Display the legal boundary polygon on an OS vector basemap.
4. **HMLR Price Paid Data**: Use the transaction-to-UPRN lookup to find matching recent records; older records may need address matching.

<figure class="diagram-figure" markdown="1">

```mermaid
flowchart LR
    accTitle: Combining HMLR and OS data
    accDescr: Resolve an address with OS Places to get a UPRN, use it to find a title boundary and transaction identifiers through separate HMLR lookups, then combine Price Paid Data and the boundary with an OS basemap.
    A[User enters an address] --> B[OS Places API]
    B --> C[UPRN]
    C --> D[HMLR UPRN lookup]
    D --> E[Title number]
    E --> F[HMLR National Polygon Service]
    F --> G[Property view]
    H[OS vector basemap] --> G
    C --> I[Transaction-to-UPRN lookup]
    I --> K[Transaction identifiers]
    K --> J[HMLR Price Paid Data]
    J --> G
```

<figcaption>Use the UPRN and HMLR lookups to bring title boundaries and available recent transactions into a property view.</figcaption>
</figure>

The UPRN lookup joins to Price Paid Data using the **transaction unique identifier**, not the title number. It covers new monthly records published from 28 August 2026, not previously published datasets; some transactions have no UPRN and a transaction can have more than one. Older or unmatched records may need address matching, which can be uncertain. See the [lookup technical specification](https://www.gov.uk/government/statistical-data-sets/technical-specification-transaction-unique-identifier-and-uprn-look-up-table-dataset) for limitations.

Need advice on property data schemas? [Book a 30-minute tech clinic]({{ site.baseurl }}/working-with-tech-team/).
