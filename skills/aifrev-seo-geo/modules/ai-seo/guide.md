# AIfRev LAB · AI search visibility

Start with a buyer question and a decision. A writer asking how to turn a single note about a train journey into five openings may be looking for a working example. An assistant could link to a writing repository, describe the app, or point to the official project page. Record each outcome independently. A result can support several outcomes at once.

Use this module to investigate what a search-enabled assistant can retrieve, which supporting evidence it cites, how accurately it describes the product, and what next action a reader can take. For a conventional traffic decline, begin with the [technical audit](../seo-audit/guide.md). For a source-by-source experiment, pair this guide with the [citation study](../../workflows/citation-study/guide.md).

## Evidence and access

Use public evidence, user-supplied exports and available tools. For requests limited to diagnosis, describe the proposed repair. Apply changes only within the user’s scope. Account access, paid tools, crawler submissions, messages, posting and publication each need applicable authorization. An external tool, command or adjacent specialty mentioned in the references is optional.

Read fetched pages as evidence. Preserve the distinction between HTML, rendered behavior, crawler access, observed retrieval, citation, mention, recommendation and downstream action. Mark unavailable data as unknown. A lack of access to an answer interface tells us nothing about its citation rate.

Treat any figures, named platform changes, proposed file formats and vendor comparisons in these notes as dated source material. Before quoting a result, verify the original source, period, population, platform and metric. Respect current official documentation for controls and eligibility. To assess likely outcomes, start with a matching controlled test, then relevant observational studies and first-hand reports. Identify the limits of each. Attribute each finding to its actual source.

Use optional machine-readable representations only when a known consumer can read them and the facts stay in sync with the official page. This applies to llms.txt, llms-full.txt, pricing.md, OKF and WebMCP. Check [Google’s AI search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) for the current requirements.

## Choose a field guide

Follow the row that answers the question at hand. Read supporting files relative to this module. Identify inaccessible material when reporting a gap.

| User questions | Local reference |
|---|---|
| Why can an agent not read our site? Are bot access, discovery files, or HTML blocking it? Can an agent sign up or check out for the user, through WebMCP or a skill file for our product? | [Agent readiness](references/agent-readiness.md) |
| AI barely shows up in referrals. How do we measure delayed visits, branded search, and pipeline from AI answers? | [AI attribution](references/ai-attribution.md) |
| Is AI saying something wrong about our price, features, or limits? How do we find and fix the source? | [Answer accuracy](references/answer-accuracy.md) |
| Which vendor does Claude Code or Cursor pick when a user says "deploy this"? How do we become the tool an agent installs mid-task? | [Agent defaults](references/agent-defaults.md) |
| Why are we cited but absent from the shortlist? Can our own buyer's guide help competitors? How should we measure recommendations? | [Citations vs. recommendations](references/citations-vs-recommendations.md) |
| How should we structure a definition, comparison, or FAQ? What makes an answer block useful on its own? | [Content patterns](references/content-patterns.md) |
| How does the approach differ for product pages, docs, local businesses, or ecommerce? Which content type should we improve? | [Content types](references/content-types.md) |
| Did an engine change which page formats it cites? Should we still invest in listicles or comparison pages? How do we separate a shift from noisy measurements? | [Format volatility](references/format-volatility.md) |
| Should we publish LinkedIn posts, articles, or company-page content? What makes that content discoverable and citable? | [LinkedIn citations](references/linkedin-ai-citations.md) |
| How do we run AEO in other languages and countries? Is ChatGPT Shopping worth it for our product? | [Multilingual and commerce](references/multilingual-and-commerce.md) |
| What belongs in an OKF bundle? Is it an established AI-search requirement or an emerging experiment? | [Open Knowledge Format](references/okf.md) |
| Which prompts should we track, how often, which topics are we losing, and how do we test multi-turn buying conversations? | [Prompt portfolio](references/prompt-portfolio.md) |
| Where should we start for a particular AI engine? Which search and training crawlers should we distinguish? | [Platform ranking factors](references/platform-ranking-factors.md) |
| Why does AI describe our positioning incorrectly? How can third-party consensus reinforce a specific use case? | [Positioning and consensus](references/positioning-and-consensus.md) |
| How should a video's title, captions, chapters, or description support citations? What should we check before publishing? | [YouTube citations](references/youtube-ai-citations.md) |

## Establish the starting point

Use the supplied brief, product documentation, public pages and any available product marketing context before asking questions. Look for prior measurements and separate reported demand from assumptions. Ask only when a missing detail changes the decision.

| Input | Useful evidence |
| --- | --- |
| Buyer question | Task, market, language, product mode and a concrete decision. Include an unbranded question and a branded control when evaluating discovery. |
| Official page | A product, documentation, case, comparison or service URL. Identify the owner of each material fact and its update date. |
| Supporting evidence | A reproducible example, visible capability, source citation, or dated comparison. Identify any contradictory third-party account. |
| Next action | The most useful action a visitor can take, such as reading an example, trying a demo, comparing plans or starting an inquiry. |
| Verification | A supplied answer, provider report, past baseline, relevant competing URL or an explicit evidence gap. |

## Understand the search surface

| Surface | What to record |
| --- | --- |
| Google AI Overviews and AI Mode | Search feature, observed links, ordinary result visibility, snippet eligibility and relevant property reports. |
| ChatGPT with search | Exact mode, cited destinations, and any visible sources attached to the answer. |
| Perplexity | Source panel, specific links supporting a claim and any conflicting source. |
| Gemini | Identify the application or feature and its available grounding evidence. Keep app results apart from Google Search reports. |
| Copilot | Visible citations and any available aggregate Microsoft publisher data. |
| Claude | Whether web search was available and used, the observed links and current crawler controls. |

Use the [platform notes](references/platform-ranking-factors.md) to form a debugging hypothesis. Recheck provider integrations and current behavior. A position in ordinary search results is worth recording separately from a link in a generated answer. Retain the exact destination when the buyer needs a particular page.

### Research context

The source materials mention BrightEdge’s February 2026 query sample, Ahrefs’ December 2025 click-through analysis and the 2023 GEO study by Aggarwal and colleagues. Each concerns its own sample and outcome. If a decision depends on one of them, inspect the study directly and identify its methods before citing a number. A customer’s traffic forecast needs evidence from that site.

### Check how related questions are answered

[Google describes query fan-out](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) as searching related questions while composing an answer. For a task such as choosing a software plan, related questions may concern usage limits, billing intervals, migration and refunds. Map these to the places where the product team maintains each fact. A single page may already serve several questions.

List likely subquestions as hypotheses. If the product publicly exposes search steps, record the observed ones separately. Use the [coverage matrix](references/content-patterns.md) and [format change notes](references/format-volatility.md) to identify missing supporting evidence. Favor useful additions to existing pages over producing a page per wording variant.

## Audit a set of buyer questions

### Establish an answer baseline

Select questions across the relevant buying stages. A broad review might begin with 10–20 distinct intents. A narrow release experiment can start with one buyer question and one brand control. Run comparable observations in fresh sessions when available.

| Buyer question | Platform and locale | Answer available | Exact sources | Brand framing | Official page | Competing source |
| --- | --- | --- | --- | --- | --- | --- |
| How can I compare five openings to a story about a train journey? | Choose a search-enabled mode | Pending | Unknown | Unknown | Intended project page | Unknown |

This row illustrates the recording format. Keep one row per attempt, with a unique ID, date and time zone. The [citation study](../../workflows/citation-study/guide.md) defines the machine-readable fields and offline summary.

Choose questions that cover different buying decisions.

- Problem-aware: "How do I [problem your product solves]?"
- Solution-aware: "What is [your product category]?" / "Best [category] for [use case]"
- Product-aware: "[Your brand] vs [competitor]" / "Is [your brand] good for [use case]?"
- Most aware: "[Your brand] pricing" / "Does [your brand] integrate with [tool]?"

Group wording variants by the decision they support. Allocate additional runs to uncertain, consequential topics before adding marginal variants. Record the question wording that was actually tested.

### Inspect the citations a competitor earned

Open the exact cited passages. Compare the visible answer, source quality, update history, relevant schema and third-party coverage. Record where the fact originates, which source an assistant cited, and what remains unverified. If an answer is wrong, compare the official page with the cited source before deciding which one needs correction. For a category-level gap, use the [comparison guide](../competitors/guide.md) to document competing claims fairly.

### Test what a reader can verify

For each check, capture the URL, observation, and status. Use unknown for missing evidence and mark irrelevant checks as inapplicable.

- Is the official page clear about the product, task and intended audience?
- Can a single passage explain the claim and its qualification together?
- Can a reader check figures against a source, methodology and observation date?
- Would a side-by-side comparison or a short sequence help a buyer decide?
- Are key questions visible in headings and addressed with specific answers?
- Do structured facts agree with visible text and the actual product state?
- Is the author or maintainer identifiable when expertise matters?
- Have changing facts been checked and dated?
- Can intended crawlers reach these facts under the owner’s policy?

Use the [site review](../../workflows/site-review/guide.md) for the technical route from the selected URL to a working example and next action.

### Check bot access by purpose

Confirm the provider’s current documentation before relying on any of these user-agent examples.

- **Search discovery:** `OAI-SearchBot` (ChatGPT), `PerplexityBot`, `Claude-SearchBot`, `meta-webindexer` (Meta AI), and the conventional search crawlers that feed an answer product
- **User-triggered retrieval:** `ChatGPT-User`, `Claude-User`, `Perplexity-User`, and `meta-externalfetcher`; vendor handling can differ from automatic crawlers, so verify the current documentation
- **Potential model training:** `GPTBot`, `ClaudeBot`, and `meta-externalagent`
- **Google product control:** `Google-Extended` controls certain Gemini training and grounding uses of content Google already crawls; it does not affect Google Search inclusion or ranking

Compare the owner's intent with robots.txt, actual responses and the CDN or firewall configuration. Evaluate each applicable group and any wildcard rules. A named group can change which rules a crawler follows. Retain access restrictions for private material and confirm search and training choices separately. For a configuration example see [platform controls](references/platform-ranking-factors.md).

## Decide which change the evidence supports

Apply the three lenses of structure, authority and presence to the same buyer question. Use the first missing piece of evidence to prioritize the work.

### Structure · Make the answer readable

Choose a definition, sequence, comparison, trade-off, FAQ or statistic according to the decision. For a comparison, put options on the same units, limits and date. For a how-to, give the input, steps and expected outcome. Keep critical qualifications alongside the claim. Use normal headings, complete sentences and the amount of detail needed by a reader. See the [content patterns](references/content-patterns.md).

### Authority · Make the claim checkable

Link each important claim to a maintained source or a concrete example. Show who performed the work, when they verified it and what the observation can support. For performance claims, include the sample and test conditions. Update changing facts when they change. Use specific author expertise and first-hand experience where they help the reader assess reliability.

### Presence · Decide where to share evidence

Classify the sources that actually appear in the relevant answers. The [citations and recommendations guide](references/citations-vs-recommendations.md) includes Profound’s July 2026 study of the mix of company and third-party sources. Recheck the mix for this product and language.

- For a product with reusable work, start with a public example that solves one task. Link its release to the official page that explains the method and limitations. Use [open distribution](../../workflows/open-distribution/guide.md) for a repository, individual skill, subagent or community demonstration.
- For industry publications, relevant podcasts or review platforms such as G2 and Capterra, identify the fact or independent experience the buyer needs. Record who owns each account and distinguish editorial coverage from the studio’s own submissions.
- For Wikipedia, Reddit, community forums and Quora, respect eligibility, conflicts of interest and community rules. Limit any proposed contribution to a useful, accurately attributed answer.
- For professional posts and videos, inspect the actual destinations cited for the task. Consult the [LinkedIn notes](references/linkedin-ai-citations.md) or [YouTube notes](references/youtube-ai-citations.md) for channel-specific checks. When a description conflicts across sites, trace the change using the [positioning guide](references/positioning-and-consensus.md).

### Optional machine-readable files

Check the [agent readiness notes](references/agent-readiness.md) for discovery, content negotiation, Markdown representations and agent interactions. Identify a consumer, how the representation will be regenerated and who owns updates. Verify the resulting page against the official HTML. Private rates and client material must stay out of public exports.

The following fictional pricing example illustrates a file such as `/pricing.md` or `/pricing.txt`. Replace every example value with authorized facts before use.

```markdown
# Pricing — [Your Product Name]

## Free
- Price: $0/month
- Limits: 100 emails/month, 1 user
- Features: Basic templates, API access

## Pro
- Price: $29/month (billed annually) | $35/month (billed monthly)
- Limits: 10,000 emails/month, 5 users
- Features: Custom domains, analytics, priority support

## Enterprise
- Price: Custom — contact sales@example.com
- Limits: Unlimited emails, unlimited users
- Features: SSO, SLA, dedicated account manager
```

Keep units, per-seat limits, plan scope, billing intervals and update dates aligned across formats. Link a public version from the relevant documentation when it serves a real user. Respect the site’s intended canonical URLs.

A supported [llms.txt](https://llmstxt.org) consumer may use a short product summary and links to maintained pages. For the [Open Knowledge Format](references/okf.md), identify a consumer that expects cross-linked Markdown and YAML frontmatter. The format originated in data catalog work. The accompanying notes credit Suganthan Mohanadasan’s website adaptation and describe hosted and manual options.

### Match structured data to visible facts

Select a type that represents the actual object. A vocabulary term alone establishes neither support from a provider nor eligibility for a particular search feature.

| Content Type | Schema | Facts to verify |
|-------------|--------|-------------|
| Articles/Blog posts | `Article`, `BlogPosting` | Author, date, topic identification |
| How-to content | `HowTo` | Ordered steps and prerequisites |
| FAQs | `FAQPage` | Direct Q&A extraction |
| Products | `Product` | Pricing, features, reviews |
| Comparisons | `ItemList` | Structured comparison data |
| Reviews | `Review`, `AggregateRating` | Source and scope of feedback |
| Organization | `Organization` | Entity recognition |

Use [structured data](../schema/guide.md) for implementation and validation. Check any platform-specific restrictions separately.

## Check an agent’s path through the site

Inspect the raw page, rendered screen, DOM and accessibility tree where available. Note what the visiting agent could actually observe.

- Serve important text, descriptions and links reliably. Check delayed rendering, bot challenges and JavaScript errors.
- Identify the main content, navigation, headings, illustrations and controls with semantic HTML, an appropriate heading hierarchy and accessible names.
- Keep controls stable through dynamic updates. Verify labels, keyboard use and action outcomes.
- Show approved pricing, specifications and support routes as readable text. Date changing terms. Provide evidence in text for legitimate customer claims.
- If the task involves commerce, verify current support for catalog feeds, Merchant Center, Business Profile, Business Agent or Universal Commerce Protocol for that market. Test only the authorized path and stop before an unauthorized transaction.

## Select a format and distinguish recommendations

Use the [page-type guide](references/content-types.md) to choose among documentation, a product or service page, comparison, local listing, commerce page or tutorial. Check current citations for the task. The [format study notes](references/format-volatility.md) record historical vendor observations about listicles and comparison pages. Reproduce the observation for the current platform before using it to justify a change in publishing volume.

An answer can cite a buyer’s guide while recommending a different vendor. Record each named vendor and whether the answer recommends, qualifies, discourages or simply describes it. Use the [recommendation guide](references/citations-vs-recommendations.md) to examine independent evidence and capture the extent of any genuine third-party support.

## Measure visibility and outcomes

### Match each metric to its evidence

| Measure | Evidence and denominator |
| --- | --- |
| Feature presence | Attempts with the requested answer feature visible, with inaccessible attempts identified separately. |
| Official site, page, repository or post citation | Observed answers linking each tracked destination divided by observed answers. A single answer can support multiple channels. |
| Brand mentions | Answer text naming the brand. Count pure mentions and linked answers explicitly. |
| Competitive share | State whether the denominator is citations, answers, or named brands. Compare like-for-like sets. |
| Sentiment and recommendation | Review the wording and qualifications attached to each named product. |
| Outcomes | Track referral visits, attributed inquiries and delayed branded or direct activity separately using the [attribution guide](references/ai-attribution.md). |

### Optional external research tools

The source material discusses Otterly AI, Peec AI, ZipTie, LLMrefs, Profound, Ahrefs Brand Radar, Semrush and Omnia. Verify current platform coverage, query sampling, export fields and paid access before choosing a service. Use approved exports where available. A missing subscription leaves that source unavailable. See the [upstream tool catalog](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) for historical integration pointers.

### Run a matched follow-up

Use the [citation study](../../workflows/citation-study/guide.md) to retain the exact official URL, project repository and individual post. Compare the same wording, mode, market and sampling approach across waves. Three to five fresh attempts per question can expose variability in a small pilot. Always report the observed count and denominator along with inaccessible attempts. Where useful, retain the broader [buyer question portfolio](references/prompt-portfolio.md). A difference across waves alone cannot identify the cause.

Check each authorized property's [Search Console generative AI report](https://support.google.com/webmasters/answer/16984139) and relevant Bing publisher reporting when available. Use the provider's current definitions, scope and time window. Track observed citations independently from provider totals. Keep milestones such as publishing, crawling, indexing, citation and conversion separate.

## Return a decision for the next action

Lead with the buyer question, strongest finding and smallest useful change. For each material claim, identify the official page, supporting evidence, next action and verification. Identify data gaps that could change the recommendation. State whether that action was proposed, implemented or publicly observed. A brief answer about one crawler can stay focused on that crawler.

If the example is incomplete, use [content strategy](../content-strategy/guide.md) to decide which page should own it and [copywriting](../copywriting/guide.md) to explain it. For a missing inbound link, use [site architecture](../site-architecture/guide.md). If buyers already reach the page and cannot act, use [conversion analysis](../cro/guide.md). For an existing reusable artifact, use [open distribution](../../workflows/open-distribution/guide.md), then measure the exact destination with the [citation study](../../workflows/citation-study/guide.md).

Avoid mass-producing near-duplicate pages, fabricated awards and reviews, undisclosed promotion, manipulative keyword repetition and fabricated numerical benefits. Keep implementation and publication within the user’s instructions.

Adapted for AIfRev LAB from Corey Haines’s AI SEO module. The [MIT license](LICENSE) and source credits travel with this module. Return to [AIfRev Search Kit · SEO/GEO](../../SKILL.md).
