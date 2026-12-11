# Site review

Follow one real question from a search result to a verifiable outcome. Start with the requested URL, audience, market, and intended action. If the query is inferred, label it as a hypothesis. Preserve the user's scope when they ask about a single issue.

For content planning, competitor comparisons, or a choice between revising and creating a page, use [Choose a page for a buyer task](references/page-choice.md).

## Trace the route

Draw a short path using observed links. A service page may answer who can do the work, a case may document the constraints, and a demo may let the buyer inspect the result. One page can do all three jobs. Mark each missing or broken connection at its source.

1. **Entry.** Inspect the requested public URL, redirect chain, final status, `X-Robots-Tag`, relevant robots.txt rules and source HTML. Compare rendered content if scripts supply essential text or links. Check incoming links from an actual hub and the relevant sitemap. Record a measured loading issue only with its device and data source.
2. **Identity.** For duplicates, write down the intended primary URL before comparing canonical declarations, redirects, internal links, and sitemap entries. Inspect each public host independently. A mirror may intentionally point to the primary domain. Record a search engine's selected canonical and indexed state only from its own report. [Google canonical guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
3. **Promise.** Compare title, snippet candidate, main heading, and first visible answer with the buyer's question. Capture the shortest supporting passage or interaction. Open linked evidence and verify its scope, date, and status. A working component can substantiate a demo claim. A sales outcome needs attributable data. If proof is missing, narrow the copy or name the evidence needed.
4. **Structured facts.** Match the entity, product state, author, price, reviews and other material structured fields to visible evidence. Trace IDs across linked entities. Check relevant formats and eligibility against current provider documentation before proposing markup. Remove unsupported assertions from a proposed patch. [Google structured data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
5. **Action.** Follow the path from proof to the buyer's next task, including the return path from an external repository or demo. Check label, destination, mobile usability, keyboard access and expected inputs where relevant. Stop before an unapproved submission, purchase, install or public write. Record the furthest observed step.

## Inspect a saved response

Run from this workflow directory (`workflows/site-review/`) with a public UTF-8 HTML file and its final HTTP(S) URL. Supply the intended primary URL to test a mirror or duplicate. Omit that flag when the intended destination is unknown.

```sh
python3 scripts/snapshot.py page.html --url https://mirror.example/work/demo/ --expected-canonical https://studio.example/work/demo/
```

The offline JSON inventory reports document titles, H1s, descriptions, robots directives, canonical declarations, link destinations, and JSON-LD syntax and types. Treat review flags as leads. The canonical check compares resolved strings exactly. The parser reads source tags, including potentially hidden text. Confirm effective head placement, response headers, rendered behavior, and schema meaning separately. Keep private captures and sensitive URLs out of shared reports. Exit 0 means the inventory ran, including when it found issues. Exit 2 indicates bad input.

## Deliver the decision

Return the shortest trace that explains the observed failure. Give each finding a URL, evidence, buyer consequence, smallest repair, and a check that would show the repair worked. Prioritize a blocked intended entry or broken action before polishing copy. If a rewrite helps, include the proposed line and its proof. Keep unobserved stages explicit.

For example, a landing page promising a production integration links to a static mock. Narrow the claim to “Explore the checkout prototype” and link directly to the relevant state. To restore the stronger claim, identify a reproducible integration test or public deployment that demonstrates the transaction. Verify the destination and later compare qualified actions for the same landing page and period length.

For a technical, content, or conversion repair, carry the same official page and supporting evidence into the [technical audit](../../modules/seo-audit/guide.md), [page copy](../../modules/copywriting/guide.md), or [conversion review](../../modules/cro/guide.md).
