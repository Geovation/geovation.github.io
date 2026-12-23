---
title: Coding standards
parent: Tech team
nav_order: 2
summary: "Practical shared guidelines for code, reviews, testing, and documentation."
---

# Coding standards

These are shared guidelines not a rulebook. Follow a repository's existing conventions and documented requirements. Agree project-specific exceptions with the team.

## Working with startups

We work alongside startups with different stacks, experience, and priorities. Our job is to enable them, not lock them into our preferred tools or make them dependent on us.

- Agree the outcome, constraints, and handover with the startup. Use their languages, tooling, workflows, and standards where practical, rather than asking them to adopt ours.
- Raise security, accessibility, licensing, or maintenance concerns early and agree an approach together. Follow applicable organisational and project requirements.
- Leave the startup able to understand, run, change, and own the work. Explain trade-offs, costs, and dependencies, including any risk of vendor lock-in.

## Start with the least code

The best code is often no code. First understand the problem: an existing tool, a manual process, or no change may be enough. Reuse an existing component when it fits, but consider its cost, licence, security, and long-term maintenance.

When code is needed, write the simplest clear solution that meets the need. Don't sacrifice readability, accessibility, security, or necessary tests, and avoid building features before they're useful.

{% include repo_card.html
  repo="kelseyhightower/nocode"
  title="No Code"
  description="Kelsey Hightower's reminder that code we don't write doesn't need to be maintained."
%}

{% include essential_reading.html
  title="The best code is no code at all"
  url="https://blog.codinghorror.com/the-best-code-is-no-code-at-all/"
  source="Jeff Atwood, Coding Horror"
  description="A reflection on the costs and trade-offs of writing and maintaining code."
%}

{% include essential_reading.html
  title="Yagni"
  url="https://martinfowler.com/bliki/Yagni.html"
  source="Martin Fowler"
  description="Why building a feature for an imagined future need can cost more than waiting until it is needed."
%}

## Government context

Geovation is run by [Ordnance Survey](https://www.gov.uk/government/organisations/ordnance-survey), a government-owned company and public corporation. Government guidance is a useful foundation for our work, including understanding user needs, accessibility, reuse, and working in the open. Check which organisational policies, service standards, and assurance requirements apply to each project.

{% include essential_reading.html
  title="Service Manual"
  url="https://www.gov.uk/service-manual"
  source="GOV.UK"
  description="Practical government guidance for researching, designing, building, and running services."
%}

{% include essential_reading.html
  title="The Technology Code of Practice"
  url="https://www.gov.uk/guidance/the-technology-code-of-practice"
  source="GOV.UK"
  description="Government principles for technology decisions, from user needs and accessibility to open source and avoiding lock-in."
%}

{% include essential_reading.html
  title="Making source code open and reusable"
  url="https://www.gov.uk/service-manual/technology/making-source-code-open-and-reusable"
  source="GOV.UK Service Manual"
  description="How to work in the open, make code reusable, and protect information that should not be published."
%}

## Use established guidance

There is no single coding standard for every language or team. Prefer a project's existing conventions; for a new project, agree a recognised guide and automate the relevant checks rather than inventing a style guide. These are useful references, not a requirement to adopt all of them:

{% include essential_reading.html
  title="PEP 8: Style guide for Python code"
  url="https://peps.python.org/pep-0008/"
  source="Python"
  description="The Python community's established style guide, including a reminder to respect existing project conventions."
%}

{% include essential_reading.html
  title="Google style guides"
  url="https://google.github.io/styleguide/"
  source="Google"
  description="Language-specific guides for projects that need an established starting point, including JavaScript, TypeScript, Python, and Go."
%}

{% include essential_reading.html
  title="Web Content Accessibility Guidelines (WCAG) 2.2"
  url="https://www.w3.org/TR/WCAG22/"
  source="W3C"
  description="The web accessibility standard; agree the applicable conformance target and test with people as well as automated tools."
%}

{% include essential_reading.html
  title="OWASP cheat sheet series"
  url="https://cheatsheetseries.owasp.org/"
  source="OWASP"
  description="Practical security guidance for specific application development topics."
%}

## Build for people

- Choose the simplest approach that meets user needs.
- Consider accessibility, privacy, security, and the people who will operate and maintain the service from the start.
- Follow secure by design principles (OS security people are keen on saying this and they're right)
- Validate inputs, handle errors explicitly, and always avoid logging secrets or personal information.
- Document assumptions, data provenance, licences, and important decisions where future contributors can find them.

## Check your work

- Use automatic formatting and linting and checking where available. They make it easier for others to read your code as well as making your life easier.
- Add or update tests for behaviour that changes, including meaningful failure cases. Ensure you run tests
- Check dependencies and data licences before introducing them.

## Work in the open

- Use public issues and pull requests for work that can be shared. Do not publish confidential information, personal data, or restricted data.
- Keep credentials and generated secrets out of source control. We embrace working in the open as being the most secure way of doing things, but that's only true if we're also responsible about what we publish
- Keep pull requests reviewable. Explain the problem, the change, how it was tested, and any limitations or follow-up work.
- Review constructively and ask questions early. Follow the repository's review and deployment process rather than assuming every project works the same way.
- Keep setup instructions and examples current. Use the [Cayman project theme]({{ site.baseurl }}/tech-team/cayman-theme/) when a simple GitHub Pages project site is appropriate.
