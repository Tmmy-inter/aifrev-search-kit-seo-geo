# Citation study

Start with a decision. For a studio publishing a tool, ask whether prospective users can find its worked example on the studio site. A repository link alone answers a different question about developer discovery.

## Design the comparison

1. Choose a specific task for a stranger to solve. Pair a **case** question free of brand names, domains and other identifying hints with a **brand** control asking where to find the named project. Keep the wording, model or product mode, language, region and repeat count stable across waves. Start fresh sessions and log the date and offset for each attempt.
2. Capture the baseline before the change when possible. Record the release date, affected URLs, other changes and follow-up window separately. With only post-release data, report the current sample. Prefer a second, unchanged case as a comparison when available.
3. Inspect the actual answer and its sources. Count a mention only when the answer text names the project or brand. Save public citation destinations that support the relevant claim, resolving wrappers first. Record misleading citations and inaccurate claims separately for correction. Keep evidence notes private and keyed by observation ID. Exclude chat IDs, account data and private transcripts from shared files.
4. Record a complete answer with zero sources as an observation. Use `unavailable` for an inaccessible product, incomplete source display, refusal or other unobservable result. Never fill a missing provider with another search engine's output.

## Run the local ledger

From this workflow directory (`workflows/citation-study/`), run `python3 scripts/summarize.py assets/sample.json`. The tool reads a JSON file offline. Copy [the synthetic study](assets/sample.json) and replace its inputs for a real study.

- `targets.site` lists official origins. Add verified aliases explicitly. Optional `targets.page` lists full URLs of specific case pages under those origins. A matching page counts toward both `page` and `site`. An omitted or empty page list produces `page: null` for untracked pages.
- `targets.repo` lists GitHub project roots, including the owner and repository. `targets.social` lists the exact posts being tracked. Use empty lists for unused channels. Site and repository matches include descendant paths. Page and social matches require an exact path. Target URLs must be query-free. Citation matching ignores queries, fragments and trailing slashes. Exclude resources whose identity depends on a query string or fragment.
- Each `questions` entry gives a stable ID, `kind` of `case` or `brand` and the exact `text`. Use a new ID when changing the wording.
- Each `observations` row needs a unique `id`, `wave`, `platform` including mode, `locale`, ISO `time` with UTC offset and `question` ID. Supply a boolean `mention` and a list of supporting `urls` for an observed answer, or a nonempty `unavailable` reason in place of both fields.

Each output row groups one question, platform, locale and wave. Counts use **observed answers** as the denominator. Each answer contributes at most one hit per channel. Channels overlap. `mention_only` means the answer names the entity without a tracked citation. `no_sources` counts answers with an empty source list. A zero denominator yields no rate.

The simulated case baseline should show 2 observed, 1 unavailable, 1 mention only, 1 repository citation, 1 answer without sources and 0 website citations. The follow-up case shows 1 website hit, 1 exact case page hit and 1 social hit across 2 observed answers. The brand control cites the homepage, giving 1/1 for the website and 0/1 for the case page. These tiny samples demonstrate counting behavior only.

## Interpret the gap

Report fractions, the missing attempts and the exact citation URLs supporting the decision. Compare matched groups only. If a repository is cited and the site is absent, inspect what additional evidence the site offers, such as a failed run with a corrected output. If only the brand control succeeds, test whether the case page describes the user's task in plain language. A before/after change alone cannot establish causation.

Keep provider reports and downstream outcomes separate from the answer sample.

- [Google Search Console](https://support.google.com/webmasters/answer/16984139) reports impressions and clicks from supported Search AI features. Check property availability and avoid adding overlapping Web totals. The Gemini app falls outside this report.
- [Bing AI Performance](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/) reports citations across supported experiences and a sample of grounding queries. Report its URL counts in their own time window.
- Attribute visits using observed referrals or campaign tags, then count qualified inquiries using the site's defined conversion event. Missing analytics remain unknown. Never infer traffic, recommendation quality or sales from a source link.

Use the [AI search guidance](../../modules/ai-seo/guide.md) to interpret retrieval, source selection and attribution. If the sampled answers consistently link to a repository alone, inspect the [distribution plan](../open-distribution/guide.md) and the [path to the official page](../site-review/guide.md) before proposing a new release.
