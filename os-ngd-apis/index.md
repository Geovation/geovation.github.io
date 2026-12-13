---
title: Using OS NGD APIs
summary: "Practical OS National Geographic Database queries, Python wrappers, and deployment templates."
parent: Tools and guides
nav_order: 2
has_children: false
published: true
---

# Using OS NGD APIs

The Ordnance Survey National Geographic Database (OS NGD) APIs let you query Great Britain's core spatial layers directly from code across nine themes (Building, Address, Transport, Land, Water, Structures, and more).

Access is managed through the [OS Data Hub](https://osdatahub.os.uk/).

## Quick API query patterns

Set `OS_API_KEY` in your shell to a key with access to OS NGD API - Features. The examples use `curl` and `jq`.

{% capture ngd_bbox_curl %}
curl -fsSG 'https://api.os.uk/features/ngd/ofa/v1/collections/bld-fts-buildingpart-2/items' \
  --data-urlencode 'bbox=-0.100,51.520,-0.095,51.525' --data-urlencode 'limit=10' \
  --data-urlencode "key=$OS_API_KEY" | jq '.features[0].properties'
{% endcapture %}
{% include code_snippet.html
  title="1. Bounding box query (GeoJSON)"
  description="Query building features within a WGS84 bounding box [minX, minY, maxX, maxY]."
  lang="bash"
  code=ngd_bbox_curl
%}

{% include code_snippet.html
  title="2. Discover available collections"
  description="List NGD feature collection identifiers; this endpoint does not need an API key."
  lang="bash"
  code="curl -fsS 'https://api.os.uk/features/ngd/ofa/v1/collections' | jq '.collections[] | {id: .id, title: .title}'"
%}

## NGD wrappers

Querying the raw NGD API across multiple collections or large boundary polygons means handling pagination, coordinate transformations, and rate limits yourself.

To save you writing all that plumbing, Murray in our Tech Team built the open-source **Catalyst NGD Wrappers**:

{% include repo_card.html
  repo="Geovation/catalyst-ngd-wrappers-python"
  license="MIT"
  title="catalyst-ngd-wrappers-python"
  tag="Python"
  description="Lightweight Python client handling automatic pagination, collection lookups, and WKT or GeoJSON polygon queries."
%}

{% include repo_card.html
  repo="Geovation/catalyst-ngd-wrappers-azure"
  tests_url="https://github.com/Geovation/catalyst-ngd-wrappers-azure/blob/main/unit_tests.py"
  title="catalyst-ngd-wrappers-azure"
  tag="Azure Functions"
  description="Serverless Python Azure Function app pre-configured to proxy OS NGD Features API requests."
%}

{% include repo_card.html
  repo="Geovation/catalyst-ngd-wrappers-aws"
  tests_url="https://github.com/Geovation/catalyst-ngd-wrappers-aws/blob/main/unit_tests.py"
  title="catalyst-ngd-wrappers-aws"
  tag="AWS Lambda"
  description="Serverless Python AWS Lambda function pre-configured to proxy OS NGD Features API requests."
%}

{% include repo_card.html
  repo="Geovation/catalyst-deployment"
  license="MIT"
  title="catalyst-deployment"
  tag="Azure Bicep & AWS CloudFormation"
  description="1-Click infrastructure-as-code templates to deploy the NGD API wrappers and ONS proxy services."
%}

### Example: querying with the Catalyst Python wrapper

Install the package using the [wrapper's installation instructions](https://github.com/Geovation/catalyst-ngd-wrappers-python#installation), and set `OS_API_KEY` in your shell.

{% include code_snippet.html
  title="Query polygon intersection with Python wrapper"
  description="Fetch building parts inside a WKT polygon boundary with automatic pagination."
  lang="python"
  code="import os
from catalyst_ngd_wrappers import items

results = items(
    collection='bld-fts-buildingpart-2',
    params={'key': os.environ['OS_API_KEY'], 'limit': 50},
    authenticate=False,
    log_request_details=False,
    wkt='POLYGON((-0.10 51.52, -0.09 51.52, -0.09 51.53, -0.10 51.53, -0.10 51.52))'
)

print(results)"
%}

## Official documentation

- [OS NGD technical documentation](https://docs.os.uk/osngd)
- [OS NGD data viewer](https://experience.arcgis.com/experience/88055eb5644e4d7aac88479c3f3e0a42/)
- [OS Data Hub plans](https://osdatahub.os.uk/)
