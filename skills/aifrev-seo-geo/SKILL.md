---
name: aifrev-seo-geo
description: Use the AIfRev LAB SEO and GEO workflow for website audits, page architecture, structured data, editorial planning, comparisons, conversion copy, open-source distribution and measurement of AI citations to official pages.
---

# AIfRev Search Kit · SEO/GEO

Maintained by [AIfRev LAB](https://aifrev.com/work/aifrev-search-kit/). [Module authors and licenses](NOTICE.md)

Help a person find the right official page, verify a claim there, and take the intended next action. Start from the task the user actually requested. For a single issue, open the relevant guide and give the finding or deliverable directly. For work spanning several disciplines, carry the same buyer question, official page, supporting evidence, next action and verification through the selected guides. Most requests need only a few of them.

## Choose the guide by the decision

| Decision | Guide | Concrete output |
| --- | --- | --- |
| Why is the website or a location/language page hard to find? | [Technical search audit](modules/seo-audit/guide.md) | Prioritized diagnosis with the evidence needed to verify the fix |
| What structured data describes the visible facts? | [Structured data](modules/schema/guide.md) | Applicable types, implementation and validation against the official page |
| Where should a page live, and how will visitors reach it? | [Site architecture](modules/site-architecture/guide.md) | URL hierarchy, navigation, internal links or migration map |
| Which buyer questions deserve a new page or an update? | [Content strategy](modules/content-strategy/guide.md) | Prioritized topics linked to intent, suitable pages and publication opportunities |
| How does a product appear in AI answers, and what could explain the result? | [AI search visibility](modules/ai-seo/guide.md) | Platform-specific diagnosis with supporting sources, evidence gaps and a measurement plan |
| Where do interested visitors abandon the intended action? | [Conversion review](modules/cro/guide.md) | Prioritized friction points and a measurable change or experiment |
| How should a page describe the offer and prompt action? | [Website copy](modules/copywriting/guide.md) | Page-ready copy with claims tied to supporting evidence |
| Which alternative is the right fit for a particular buyer? | [Competitor comparisons](modules/competitors/guide.md) | Sourced comparison criteria, page structure and fair suitability statements |
| Does a real page or mirror deliver on its promise? | [Official page and mirror review](workflows/site-review/guide.md) | Buyer path, source HTML inventory and optional expected-canonical check |
| Which skill, subagent or example is worth opening to others? | [Open-source and social distribution](workflows/open-distribution/guide.md) | Release candidate, useful example, official/repository destinations and channel draft |
| Did an answer link to the official case, another site page, a repository or a post? | [Citation study](workflows/citation-study/guide.md) | Per-question counts with visible denominators and separate unavailable attempts |

## Carry evidence between guides

- **A new service or a site review.** Inspect entry URLs and crawl/index evidence first when discovery is the issue. Use architecture and content strategy to choose the destination. Give the copy and conversion modules the actual page, buyer question and proof for its promise. Add schema only when the visible content supports it. Document the verification that would change the decision.
- **A public skill or case launch.** Use content strategy or a comparison to identify the user task. Select an independently useful example in open distribution. Give the citation study the exact URLs and record a baseline if the user wants to measure change. Carry the release date and channel permalink into the follow-up. A draft, a public release, and an observed citation are distinct events.
- **A missing citation or inquiry.** Inspect one actual answer and its destination URLs. A link to the repository can be valuable even when the official page is absent. Check which evidence the official page offers before proposing edits. With official-page citations but few inquiries, inspect the landing-page action and available conversion data. When evidence is missing, state what observation would distinguish the explanations.

For tasks spanning modules, the [fictional Story Lab record](references/story-lab-record.md) shows what to carry forward. Use as much of that record as the requested deliverable needs. Give the user one coherent result in their language, with observed facts, proposed changes and unmeasured outcomes clearly identified. Where a source guide cites a study, a product feature or a platform rule, check the original current source before using it for a live decision. Keep public release, account changes and submissions within the user's authorization.

## Offline tools

Run from the installed skill directory. Both commands use the Python 3 standard library.

```sh
python3 workflows/site-review/scripts/snapshot.py workflows/site-review/assets/mirror.html --url https://mirror.example/work/sample/ --expected-canonical https://studio.example/work/sample/
python3 workflows/citation-study/scripts/summarize.py workflows/citation-study/assets/sample.json
```

The first fixture deliberately declares the mirror as canonical. The second holds simulated responses; it can be replaced with a real observation file using the [citation study format](workflows/citation-study/guide.md). The optional [source-reader subagent](workflows/open-distribution/assets/aifrev_source_reader.toml) can review supplied public claims and artifacts. A separate installation of the original eight skills is unnecessary. [Credits and licenses](NOTICE.md)
