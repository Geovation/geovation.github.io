---
title: Code examples
summary: "Individual Python labs for OS Places, NGD Features, and joining APIs, linked directly to the scripts."
parent: Tools and guides
nav_order: 8
has_children: false
published: true
---

# Code examples

These are a set of practical labs from the Geovation Tech Team. Each link opens the individual example on GitHub, where you can read or download the full script. We keep the code in [Geovation/code_examples_labs](https://github.com/Geovation/code_examples_labs) rather than duplicating it here.

## Before you start

The majority of examples require an OS API key. If you are developing a product you can have your project set to development mode rather than production.

- Use Python and install the dependencies imported by your chosen script. Most examples use `requests`; the street-search example also uses `shapely`.
- Create an [OS Data Hub](https://osdatahub.os.uk/) project with access to the APIs the example calls. Replace the API-key placeholder locally and never commit a real key.
- Check the script's collection versions, coordinates, input values, and data licensing before running it.
- Code examples are MIT licensed. OS data and API terms apply separately.

For bulk address matching, you can refer to the repository's [sample address CSV](https://github.com/Geovation/code_examples_labs/blob/master/Data/sample_addresses.csv).

See [Using OS NGD APIs]({{ site.baseurl }}/os-ngd-apis/) for API setup and reusable wrappers.

{% for section in site.data.code_examples %}

## {{ section.title }}

<div class="portal-grid example-grid">
  {% for example in section.examples %}
  <a class="portal-card" href="https://github.com/Geovation/code_examples_labs/blob/master/{{ example.path | escape }}" aria-label="View {{ example.title | escape }} Python example">
    <span class="portal-card-title">{{ example.title | escape }}</span>
    <p><strong>What:</strong> {{ example.what | escape }}</p>
    <p><strong>Why:</strong> {{ example.why | escape }}</p>
    <span class="example-card-action">View Python example &rarr;</span>
  </a>
  {% endfor %}
</div>
{% endfor %}

For end-to-end architecture ideas, see [Example workflows]({{ site.baseurl }}/patterns/).
