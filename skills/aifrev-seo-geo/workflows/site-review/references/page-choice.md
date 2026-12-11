# Choose a page for a buyer task

Start with a decision a visitor can finish. Capture the exact query, date, search surface, region and language where available. Label inferred demand. Open the competing results that solve the same task, including tools, repositories and documentation. Record the deliverable each offers and what the visitor can verify before committing. Mark inaccessible results as unknown.

For each named comparison, retain the product, version or plan when relevant, shared task, input, documented outcome, first-party URL, date checked, and whether the evidence came from documentation or a direct run. Apply the same criteria to both sides. State where each option fits. Leave an unobserved feature unknown and recheck changing facts before publication.

Map the question to the existing page inventory. Update the closest page if the visitor, decision and action match. Add a section or worked example when proof is the only gap. Create a page when a distinct task has its own evidence, a useful next action and a natural incoming link. If two pages compete for the same task, identify the stronger destination and propose routing changes for review. Defer a new page when its only distinction is wording.

## Worked example — checking a mirror before release

A release engineer has a saved HTML file and wants to check whether a mirror names the intended primary URL. This is a hypothetical user need. An English web search on 2026-12-11 used `compare HTML file canonical robots JSON-LD SEO offline local HTML file linter CLI validation structured metadata saved HTML files`. The search region was unavailable.

| Option checked on 2026-12-11 | Input and evidence | Where it fits |
| --- | --- | --- |
| mcp-web-validator, local `seo.metadata` | The maintainer documents offline checks of supplied HTML, including canonical tags, in an MCP client. Documentation reviewed, version unspecified. [Maintainer README](https://github.com/AKzar1el/mcp-web-validator) | An engineer who already uses an MCP client can inspect supplied markup there. |
| AIfRev LAB snapshot CLI | A local run with a saved file, final mirror URL and expected primary URL resolved a relative declaration against the document base. A second fixture pointing at the mirror root raised `canonical_differs_from_expected`. [Python source](../scripts/snapshot.py) | An engineer reviewing a static export can compare an explicit expected URL with one Python command. |

The existing [saved-response instructions](../guide.md#inspect-a-saved-response) already serve this job. Add the mismatch example beside the command. A standalone migration guide would need a different task, such as reconciling redirects and server headers across hosts, plus its own captures and a link from deployment documentation.

**Proposed copy**  
Check where your mirror points before release. Give the script a saved page, its final URL and the primary URL you expect. Read the resolved canonical and any mismatch in the JSON output.

**Proposed action**  
[Run the mirror check](../guide.md#inspect-a-saved-response)

Verify that following the link reveals a runnable command. Track visits to the instructions separately from reported successful runs.
