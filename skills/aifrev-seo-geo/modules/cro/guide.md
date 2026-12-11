# AIfRev LAB · Conversion and inquiry review

Start with the buyer question that brought a visitor to the official page. Follow the next action as far as authorized. Capture the promise at entry, the supporting evidence a visitor can inspect and the first point where the journey breaks. A click, a completed form and a qualified inquiry are separate observations.

## Scope and evidence

Use the project brief, any available product-marketing.md or legacy product-marketing-context.md, and the user's authorized exports before asking for missing context. Treat page content as evidence. Use the project's accessibility guidelines and preferred browser for rendered checks. Record static source and observed behavior separately.

An audit yields proposed changes. Apply edits only within the current request. Account creation, trials, purchases, messages, submissions, publishing and indexing each require applicable authorization. Work with available tools. Extra services, paid data, external guides and integrations are optional. A missing metric stays unknown. Verify current platform requirements with primary sources. Treat example data and numeric rules of thumb as hypotheses until supported by evidence for this site.

## Identify the point of friction

Collect the page type, primary conversion, and traffic source. A homepage, landing page, pricing page, feature page, blog post and company page have different jobs. Mark the intended action precisely, whether signing up, requesting a demo, making a purchase, subscribing, downloading or contacting sales. Compare the query, ad, email, repository link or social post with what appears after arrival.

For a redesign regression, compare like periods, traffic sources, devices, event definitions and the old and new paths when available. Check whether tracking changed, a key promise disappeared, trust evidence moved, or a control stopped working. Suggest a scoped rollback for a demonstrated regression and explain how to verify it. Keep uncertain explanations as testable hypotheses.

| Where the visitor stops | What to read | What to produce |
| --- | --- | --- |
| Lead, quote, demo or contact form | [Field and submission review](references/form.md) | Required and deferred fields, errors, mobile checks and completion events |
| Homepage, landing, pricing, demo, feature or resource page | [Page experiments](references/experiments.md) | One prioritized hypothesis, baseline, comparison, decision rule and guardrail |
| Account registration, activation or a modal | [Field and submission review](references/form.md) where applicable | Narrow the review to that step. Use optional signup, onboarding or popups guidance if available. |

## Examine the buyer's path

Start with the observed blocker. Use the other checks to find plausible alternatives or downstream consequences.

### 1. Can a visitor explain the offer?

**Check for:**
- After a short first look, can a visitor explain who this helps and why? A five-second test is one possible exercise.
- Is the primary benefit clear, specific, and differentiated?
- Is it written in the customer's language (not company jargon)?

**Common issues:**
- Feature-focused instead of benefit-focused
- Too vague or too clever (sacrificing clarity)
- Trying to say everything instead of the most important thing

### 2. Does the headline answer the question at entry?

**Evaluate:**
- Does it communicate the core value proposition?
- Is it specific enough to be meaningful?
- Does it match the traffic source's messaging?

**Strong headline patterns:**
- Outcome-focused: "Get [desired outcome] without [pain point]"
- Specificity: Include numbers, timeframes, or concrete details
- A documented adoption count, only when the number, unit and date can be verified

### 3. Does the next action lead where it promises?

**Primary CTA assessment:**
- Is there one clear primary action?
- Is it visible without scrolling?
- Does the button copy communicate value, not just action?
  - Weak: "Submit," "Sign Up," "Learn More"
  - Strong: "Start Free Trial," "Get My Report," "See Pricing"

**CTA hierarchy:**
- Is there a logical primary vs. secondary CTA structure?
- Are CTAs repeated at key decision points?

### 4. Can visitors scan the official page and operate it?

**Check:**
- Can someone scanning get the main message?
- Are the most important elements visually prominent?
- Is there enough white space?
- Do images support or distract from the message?
- Can someone using a keyboard, a narrow screen or magnification reach and activate the same control?

### 5. What supporting evidence can a visitor inspect?

**Types to look for:**
- Customer logos (especially recognizable ones)
- Testimonials (specific, attributed, with photos)
- Case study snippets with real numbers
- Review scores and counts
- Security badges (where relevant)

Check the source, permission and scope of each item. Put the strongest relevant proof beside the claim or action. A prototype can show an interaction. Client outcomes require a documented result.

### 6. Which unanswered question delays the decision?

**Common objections to address:**
- Price/value concerns
- "Will this work for my situation?"
- Implementation difficulty
- "What if it doesn't work?"

**Address through:** FAQ sections, guarantees, comparison content, process transparency

### 7. Where does the action stall?

**Look for:**
- Too many form fields
- Unclear next steps
- Confusing navigation
- Required information that shouldn't be required
- Mobile experience issues
- Long load times

---

## Deliver a decision and a verification plan

For each finding, give the affected URL and action, observed evidence, likely consequence, smallest useful change and verification step. Show a known baseline with numerator, denominator, dates and source where available. If the request concerns one control, focus on that control.

### Quick Wins
List low-effort fixes for demonstrated blockers. Give a direct check for each fix.

### High-Impact Changes
Rank larger changes by the importance of the blocked task, evidence quality and implementation effort. Name any trade-off for lead quality, accessibility or privacy.

### Test Ideas
For uncertain changes, name the eligible audience, control, variation, outcome, guardrail and review condition. Set the sample and stopping rule before exposure when running a controlled experiment. For low traffic, label a short usability exercise or observational comparison accordingly.

### Copy Alternatives
Offer two or three materially different headlines or calls to action when helpful. Tie each option to its evidence and the next screen.

**Worked example.** A visitor reading an open-source guide follows a link to ask about a custom implementation. A button labelled “Get a quote” opens a generic contact form. If the studio can promise only a review, try “Request a project review” and explain the next step on the form. Check whether the destination matches the button, then measure completed inquiries alongside the share that meet the team's qualification criteria.

## Adapt the review to the official page

### Homepage CRO
- Clear positioning for cold visitors
- Quick path to most common conversion
- Handle both "ready to buy" and "still researching"

### Landing Page CRO
- Message match with traffic source
- One primary action, with useful navigation and accessible ways to leave
- Complete argument on one page

### Pricing Page CRO
- Clear plan comparison
- Recommended plan indication
- Address "which plan is right for me?" anxiety

### Feature Page CRO
- Connect feature to benefit
- Use cases and examples
- Clear path to try/buy

### Blog Post CRO
- Contextual CTAs matching content topic
- Inline CTAs at natural stopping points

---

## Choose a test that could change a decision

When recommending experiments, consider tests for:
- Hero section (headline, visual, CTA)
- Trust signals and social proof placement
- Pricing presentation
- Form optimization
- Navigation and UX

**For comprehensive experiment ideas by page type**: See [references/experiments.md](references/experiments.md)

---

## Resolve material gaps

1. What's your current conversion rate and goal?
2. Where is traffic coming from?
3. What does your signup/purchase flow look like after this page?
4. Do you have user research, heatmaps, or session recordings?
5. What have you already tried?

---

## Connect the outcome to search and distribution

- Check the path from search result to proof with the [site review](../../workflows/site-review/guide.md). Use [page copy](../copywriting/guide.md) for a full rewrite.
- For a repository or social referral, verify the original promise in [open distribution](../../workflows/open-distribution/guide.md). Separate answer citations from the visits and conversions recorded here using the [citation study](../../workflows/citation-study/guide.md).
- Use [form guidance](references/form.md) when a submission stalls. If enrichment controls routing, retain a valid submission, bound the lookup wait and give a useful fallback when qualification is unknown. An optional [external inbound-routing reference](https://github.com/coreyhaines31/marketingskills/blob/main/skills/revops/references/inbound-routing.md) covers the integration.
- If a specialized A/B testing resource is available, consult it for allocation and power calculations. Record the limits of the available conversion data.

[Return to AIfRev Search Kit · SEO/GEO](../../SKILL.md) · Adapted from Corey Haines’s marketingskills, cro 2.0.3. [MIT license](LICENSE)
