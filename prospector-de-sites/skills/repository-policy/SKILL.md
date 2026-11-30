---
name: repository-policy
instruction_language: en
description: Canonical repository-wide policy for Prospector rules, skills, QA gates, and implementation guidance. Read before adding or changing any rule or quality gate.
---

# Repository Policy

## 1. Rule authoring language

All new or modified repository rules, skill documentation, QA gate documentation, regression descriptions, and agent-facing implementation instructions MUST be written in English.

This applies to:

- `prospector-de-sites/skills/**/SKILL.md`
- rule and policy markdown files
- QA gate descriptions and failure messages added or modified in code
- regression-test names and explanatory comments added or modified in code
- agent-facing reference documents

Client-facing copy keeps the target market language. Existing legacy rule files written in another language may be migrated incrementally, but any section materially edited must be converted to English rather than extended in another language.

## 2. Fail-closed quality rules

Permanent UX, factual, safety, and conversion requirements must not exist only as prose. When the requirement can be checked deterministically, add a static/build gate and a regression that reproduces the failure that motivated the rule.

A self-authored agent report is not evidence of PASS.

## 3. Fixed conversion-control exclusivity

A public site may expose several conversion destinations in normal page content, but it must not show multiple competing fixed bottom-corner conversion launchers.

### Assistant present

When an AI assistant launcher is present:

- the assistant is the ONLY persistent fixed bottom conversion launcher;
- a floating WhatsApp button is forbidden;
- WhatsApp must remain available through normal page CTAs such as the hero, header, contact section, footer, and assistant escalation/handoff;
- cookie/privacy controls may coexist only if they are legally/functionally necessary and do not behave as a competing conversion CTA.

Required hook:

```html
<div data-role="assistant-launcher">...</div>
```

Forbidden in the same page when the assistant is present:

```html
<a data-role="floating-whatsapp">...</a>
```

### Assistant absent

When no assistant is present and verified WhatsApp is a primary conversion channel, the existing floating WhatsApp rule applies: show the floating WhatsApp only after the primary hero CTA leaves the viewport.

### Rationale

The assistant already acts as the persistent help/conversion entry point and can escalate to WhatsApp. Showing both fixed launchers creates duplicate attention targets, consumes mobile viewport space, and makes the page feel mechanically assembled.

## 4. Fixed-control enforcement

Autonomous review, browser QA, and the Vercel predeploy gate must treat these states as follows:

- assistant + floating WhatsApp => BLOCK
- assistant + no floating WhatsApp + normal WhatsApp CTAs => PASS
- no assistant + verified WhatsApp + required floating WhatsApp missing => BLOCK
- no assistant + verified WhatsApp + synchronized floating WhatsApp => PASS

Do not weaken this rule to solve a tenant-specific layout problem. Fix the tenant instead.

## 5. Google Maps review evidence integrity

Every local-business first version, review refresh, or materially revised public site that uses Google rating/review data MUST read and obey `../google-reviews-verification/SKILL.md` and MUST validate its evidence with `prospector-de-sites/google_reviews_evidence.py`.

Direct Google Maps is the canonical source. Cached snippets, CRM values, search summaries, old screenshots, and previously accepted evidence never override the current exact Maps place profile.

Publishable evidence requires:

1. the exact listing identity;
2. the visible place-profile header aggregate/count;
3. the count visible after opening the reviews panel;
4. complete traversal evidence for the current rating/review set when the public site represents individual entries;
5. evidence-to-DOM binding for every rendered review/rating item.

The two live count observations must match the structured count and the same Place ID/CID. A mismatch is a hard BLOCK.

Do not infer text-review completeness from the aggregate count. A profile may have star-only ratings. Classification must be based on a completed traversal and the number of actual observed text entries.

## 6. Review metadata provenance is mandatory

Review/rating metadata is factual business evidence. It is subject to the same non-fabrication rule as names, phone numbers, addresses, credentials, services, testimonials, and prices.

For every observed review/rating entry:

- preserve the native Google review ID when exposed;
- preserve the exact author only when observed;
- preserve the exact date/date label only when observed;
- preserve the exact rating only when observed;
- preserve exact review text only when observed and linked to verified same-place evidence;
- if author or date is unavailable, store `null` rather than inventing a replacement;
- never generate surrogate identities such as `Paciente Verificado #1`, `Reviewer #2`, `Cliente #3`, `Anonymous #4`, or analogous placeholders;
- never generate a plausible date merely to satisfy a schema or visual layout;
- never label a reviewer as a patient/client unless the source explicitly verifies that status.

A cryptographic fingerprint proves integrity of supplied values, not provenance. A valid SHA-256 over fabricated metadata is still fabricated metadata and MUST BLOCK.

Source provenance, fingerprint integrity, traversal completeness, and public binding are four separate checks. All four must PASS.

## 7. Canonical traversal semantics

When a direct Maps profile is fully traversed, `observedEntries[]` is the canonical evidence inventory.

Derived values must come from that inventory rather than being trusted as independently authored numbers:

- `observedRatingEntries = observedEntries.length`
- `observedTextReviewEntries = count(hasText === true)`
- `starOnlyRatingCount = count(hasText === false)`
- `capturedTextReviewCount = count(valid same-place text evidence records)`

Every derived/declared count must reconcile. Duplicate fingerprints or duplicate native review IDs BLOCK.

For an entry with `hasText=true`, its `textEvidenceId` must resolve to an exact verified same-place Google review. For `hasText=false`, `textEvidenceId` must be `null`.

## 8. Review classification

After complete traversal:

- `VERIFIED_STRONG`: 3 or more verified same-place Google text reviews;
- `VERIFIED_TEXT_LIMITED`: exactly 1 or 2 verified same-place Google text reviews;
- `VERIFIED_AGGREGATE_ONLY`: zero text reviews after complete traversal, with a verified aggregate;
- `COLLECTION_INCOMPLETE`: traversal or evidence reconciliation is incomplete;
- `PROFILE_CONFLICT`: identity/provenance conflict;
- `NO_USABLE_REVIEWS`: correctly identified profile has zero ratings/reviews.

Secondary platforms may add separate evidence, but they must never upgrade the Google-specific state.

## 9. Operator conflict rule

If the operator supplies a newer direct Maps observation that conflicts with stored evidence, the stored evidence becomes stale immediately and publication is blocked until recollection reconciles the values.

The autonomous adversarial review must always ask whether the live direct Maps profile currently shows a different rating/count than the active evidence and visible page. If yes or uncertain, BLOCK.

## 10. Review evidence regression requirements

Repository CI must include deterministic regressions proving at least these states fail:

- indirect/search-snippet aggregate used as publishable evidence;
- structured review count differs from the direct Maps profile-header text;
- structured review count differs from the independently observed reviews-panel count;
- newer operator direct-Maps observation conflicts with stored evidence;
- declared traversal count exceeds `observedEntries.length`;
- `capturedTextReviewCount` differs from actual text evidence;
- captured review belongs to another Place ID/CID;
- duplicate fingerprint or duplicate native review ID;
- synthetic review author such as `Paciente Verificado #1`, even when its fingerprint is valid;
- non-null author/date marked as not observed;
- generated placeholder reviewer identity or generated date used instead of `null`;
- public review UI renders an item that has no evidence binding;
- public review copy claims `patient/client` status without explicit source support;
- public review copy presents branded count labels such as `1 avaliação Google`.

Do not remove or weaken these regressions to make a tenant pass.

## 11. Frontend Design Governance — GPT-Taste as Creative Director

### 1. GPT-Taste Creative Direction
`gpt-taste` is the creative director and frontend design owner for all prospect sites.
- Generates 3 structurally distinct concepts before code (varying layout/architecture, not just color/copy).
- Selects 1 concept with recorded rationale.
- Pre-code gate: `GPT_TASTE_DESIGN_DECISION: PASS | PASS_AFTER_DIRECTION_CHANGE | BLOCKED_SKILL_UNAVAILABLE`. No code before PASS.
- Post-browser-QA gate: `GPT_TASTE_IMPLEMENTATION_REVIEW: PASS | PASS_AFTER_CHANGES | BLOCKED_SKILL_UNAVAILABLE`.
- If unavailable: fail closed. Never fabricate a fallback PASS.

### 2. OpenDesign Legacy Status
OpenDesign is no longer part of the production pipeline for schema v3+ sites. Retained solely for backwards compatibility with legacy schema v2 manifests. Future sites do not create OpenDesign artifacts.

### 3. Hard Canonical Review States
Every schema v3+ site must record:
```text
GPT_TASTE_DESIGN_DECISION:
PASS | PASS_AFTER_DIRECTION_CHANGE | BLOCKED_SKILL_UNAVAILABLE

GPT_TASTE_IMPLEMENTATION_REVIEW:
PASS | PASS_AFTER_CHANGES | BLOCKED_SKILL_UNAVAILABLE

IMPECCABLE_REVIEW:
PASS | PASS_AFTER_CHANGES | ESCALATE_TO_GPT_TASTE | BLOCKED_SKILL_UNAVAILABLE

COPYWRITING_MARKETING_REVIEW:
PASS | PASS_AFTER_CHANGES | ESCALATE_TO_GPT_TASTE | BLOCKED_SKILL_UNAVAILABLE

FACTUAL_RECHECK:
PASS | FAIL

SIGNATURE_SECTION:
PASS | FAIL
```

### 4. Cinematic & Anti-Template Design Standard
Websites must have distinctive business-specific art direction, without a default visual vocabulary.
Banned default: repetitive cookie-cutter stacks (hero -> intro -> 3 service cards -> reviews -> map -> contact).
Motion: purposeful, accessible (`prefers-reduced-motion`), mobile-safe, zero layout shift.

### 5. Design DNA & Diversity Enforcement
Every new site tracks 7 DNA fields: `heroGrammar`, `paletteFamily`, `typographyCharacter`, `layoutGrammar`, `motionLanguage`, `reviewTreatment`, `signatureModule`.
Diversity gate: compare actual candidate visuals against the complete active CRM generated-site inventory, including unpublished previews.
`DESIGN_DIVERSITY: PASS | NEEDS_DIRECTION_CHANGE`. If repeat look is detected, GPT-Taste must alter structural direction.

### 6. Signature Module Requirement
Every new site must include at least one standout interactive or high-impact module:
`SIGNATURE_SECTION: PASS | FAIL`, type, purpose, evidenceSafety.
Required HTML hook: `<section data-role="signature-section" ...>`.
Healthcare safety: no fake medical results, guarantees, or unauthorized patient before/after imagery.

### 7. Design Resource Registry & Provenance
External assets (Aura compositions, 21st.dev components, Preline primitives) are raw material, never design owners.
Every reused resource logs:
`RESOURCE_PROVENANCE: source, sourceUrl, license, commercialUse (CONFIRMED), attribution, adaptationMode`.
If custom/native: `RESOURCE_PROVENANCE: NATIVE`. Unconfirmed commercial use BLOCKS.

## 12. Expert hero full-bleed invariant

Whenever `heroVisual.kind` is `expert` or `expert-placeholder`, read and obey `../expert-hero-full-bleed/SKILL.md`.

This is a repository-level visual invariant, not an optional art-direction preference.

For expert-led heroes:

- the expert media is a full-width hero background/media plane on desktop;
- the expert media remains full width on mobile;
- framed portraits, image cards, inset portrait panels, side-image tiles, and split-column expert frames are forbidden;
- dedicated desktop/mobile assets should be used when needed to preserve composition;
- OpenDesign may not override this requirement;
- gpt-taste MUST reject or revise any OpenDesign direction that violates it, even when that direction scores higher aesthetically;
- autonomous static QA and browser QA must independently verify compliance before PASS.

Required design-read evidence for expert-led heroes:

```text
EXPERT_HERO_FULL_BLEED: PASS
EXPERT_HERO_DESKTOP_FULL_WIDTH: PASS
EXPERT_HERO_MOBILE_FULL_WIDTH: PASS
EXPERT_HERO_GPT_TASTE_JUDGED: PASS
```

Required schema v2+ manifest flags:

```json
{
  "heroVisual": {
    "expertBackgroundRequired": true,
    "desktopFullWidthRequired": true,
    "mobileFullWidthRequired": true
  }
}
```

Required HTML hooks:

```html
<section
  data-role="hero"
  data-hero-layout="full-bleed-background"
  data-hero-expert-presentation="background"
  data-hero-mobile-layout="full-width-background"
>
```

Browser QA must verify at minimum 1440x900 and 390x844 that the expert media plane spans at least 98% of the hero/viewport width and has not collapsed into a framed/inset portrait.

A gpt-taste or OpenDesign written PASS does not override failed geometry or missing hooks.

## 13. Mandatory Specialist Reviews: /impeccable and /copywriting-marketing

Before any prospect site or proposal can be marked publish-ready or deployed to production, it must pass two mandatory specialist reviews using the installed skills by their slash-command names: `/impeccable` and `/copywriting-marketing`.

### 1. Mandatory /impeccable review (Bounded Execution QA)

`/impeccable` is NOT the art director. It reviews execution craft after implementation and browser rendering.

Owns:
- pixel/craft quality;
- spacing consistency;
- responsive behavior;
- overflow;
- crop;
- contrast;
- focus/hover states;
- tap targets;
- alignment;
- visual rhythm defects;
- unfinished UI states;
- minor/moderate polish.

It may request local corrections.

It should NOT:
- replace the chosen visual direction because of personal taste;
- redesign the whole site;
- override GPT-Taste's approved art direction absent a concrete usability or quality defect.

If `/impeccable` believes the design direction itself is fundamentally defective, it must return:
```text
ESCALATE_TO_GPT_TASTE
```
rather than silently redesigning it.

Findings must be classified as:
- `CRITICAL`: must be fixed.
- `REAL IMPROVEMENT`: genuine quality/conversion lift, must be applied.
- `OPTIONAL/TASTE`: subjective preference, do not endlessly redesign.

Apply `CRITICAL` and genuine `REAL IMPROVEMENT` fixes before proceeding. Do not endlessly redesign based on subjective taste.

### 2. Mandatory /copywriting-marketing review (Bounded Message & Conversion)

After visual corrections, invoke `/copywriting-marketing` to review all user-facing copy on the site, proposal, CTA buttons, navigation, review headings/context, disclaimers, assistant launcher/greeting, and empty/disabled states.

Owns:
- customer-facing language;
- headings;
- CTA wording;
- message hierarchy;
- clarity;
- persuasion;
- proposal communication;
- removal of audit/internal jargon.

It does NOT own visual design.

It may recommend layout changes only when directly necessary for copy hierarchy (e.g. CTA buried, headline hierarchy conflicts with message, important value proposition appears too late). Such recommendations go back to GPT-Taste if they materially alter frontend structure.

Constraint: **IMPROVE THE EXPRESSION OF SUPPORTED PROPOSITIONS ONLY**.
The copywriter must not invent new business, medical, operational, or relational propositions merely because they sound better or more natural.

Specifically detect and eliminate:
- technically correct but unnatural wording;
- internal audit/evidence jargon leaking into customer-facing copy;
- robotic or bureaucratic headings;
- vague generic marketing clichés;
- unnecessary defensive caveats in prominent positions;
- awkward or passive CTAs;
- overexplaining database or provenance mechanics;
- copy reading like internal QA rather than a real business website;
- **unsupported propositions**: quality adjectives (*acolhedor, personalizado, especializado, premium*), operational claims (*agendamento, horários reservados*), medical/process claims (*diagnóstico individualizado, prevenção e cuidados clínicos gerais*), facility claims (*ambiente planejado para o seu conforto*), and relationship claims (*pacientes, clientes da clínica, nossa equipe*).

Preferred heading direction for reviews: natural customer-facing language such as "O que dizem sobre a [Clínica]" while keeping provenance/disclosure precise but unobtrusive (e.g. "Algumas avaliações públicas disponíveis no perfil da clínica."). Never label public reviewers as "pacientes" or "clientes" without verified relationship evidence.

**Evidence guardrails**:
Persuasive copy must NOT invent unsupported services, credentials, guarantees, prices, hours, fake medical claims, altered review quotes, or altered aggregate numbers. Factual evidence remains authoritative.

### 3. Factual re-check and Semantic Claim Audit

Protected-field comparison alone is NOT sufficient.

After copy edits, run `FACTUAL_RECHECK` with a **semantic claim audit**:
1. Compute user-facing copy diff.
2. Extract every added or materially strengthened assertion.
3. Classify each assertion as `SUPPORTED`, `NONFACTUAL_UI_COPY`, or `UNSUPPORTED`.
4. For `SUPPORTED`, record evidence source/reference.
5. Any `UNSUPPORTED` claim results in `FACTUAL_RECHECK: FAIL` and `SEMANTIC_CLAIM_AUDIT: FAIL`.

Protected fields (phone, WhatsApp, address, rating, count, verified services) remain checked separately. Both must pass.

### 4. Fail-closed skill semantics

Allowed states:
- `IMPECCABLE_REVIEW: PASS` or `PASS_AFTER_CHANGES`
- `COPYWRITING_MARKETING_REVIEW: PASS` or `PASS_AFTER_CHANGES`
- `BLOCKED_SKILL_UNAVAILABLE`

If either skill is unavailable:
- do not silently substitute generic LLM taste review;
- do not claim equivalent PASS;
- do not mark the lead fully publish-ready;
- fail closed and report the blocker explicitly.

A fallback may be used for development preview only, but not for canonical publish readiness.

### 5. Conflict Resolution Authority Hierarchy

When skills or perspectives conflict, authority resolves strictly in this order:

```text
FACTUAL/EVIDENCE SAFETY
>
GPT-TASTE DESIGN DIRECTION
>
/COPYWRITING-MARKETING FOR MESSAGE/COPY
>
/IMPECCABLE FOR EXECUTION CRAFT
```

Rules & Examples:
- **Impeccable dislikes the editorial layout but finds no defect:** GPT-Taste decision wins.
- **Copywriting says headline hierarchy weakens conversion:** GPT-Taste evaluates structural visual change.
- **GPT-Taste wants a service claim not supported by evidence:** Evidence wins; design adapts.
- **Impeccable finds mobile overflow:** Fix is mandatory regardless of design preference.
- **Factual sovereignty:** Neither GPT-Taste, `/impeccable`, OpenDesign, nor `/copywriting-marketing` may override factual evidence. Evidence remains sovereign.

### 6. Acceptance order (Canonical 19-step publish sequence)

The canonical sequence for lead publication is strictly:

1. evidence collection / verification
2. GPT-Taste: 3 diverse structural concepts
3. GPT-Taste: concept selection & rationale
4. Design DNA recording + diversity check
5. Signature module selection & safety check
6. Resource registry lookup (if applicable)
7. implementation / build
8. browser QA
9. GPT-Taste implementation review
10. GPT-Taste corrections (if required)
11. `/impeccable` execution review
12. impeccable corrections (if required)
13. `/copywriting-marketing` review
14. copy corrections (if required)
15. semantic + factual re-check
16. deterministic gates + proposal QA
17. Vercel build + deploy
18. live QA
19. local CRM promotion to `publicado`

Important:
GPT-Taste appears twice:
- **A. Before implementation:** art-direction owner (`GPT_TASTE_DESIGN_DECISION`).
- **B. After implementation:** verify that execution actually reflects approved direction (`GPT_TASTE_IMPLEMENTATION_REVIEW`).

A lead cannot advance to `publicado` before steps 1–18 are complete.

### 7. Reporting format

Future pipeline reports must record:

```text
FRAMEWORK:
OpenDesign production dependency: LEGACY_ONLY
GPT-Taste owner: PASS
Cinematic rule: PASS
Design DNA: PASS (7 fields recorded)
Signature module: PASS (data-role="signature-section")

RESOURCES:
Aura: [referenced/native]
21st: [adapted/none]
Preline: [primitive/none]
Pagedone: DISABLED
Resource provenance gate: PASS

MARKET:
New BR discovery: DISABLED
Existing BR leads: VALID
Tier A/B: [Tier]

TESTS:
core: PASS
sites: PASS
doctor: PASS
self-test: PASS

GIT:
commit: [hash]
worktree: CLEAN

OUTREACH:
messages: 0
```

## 14. Global Market Acquisition Policy

- **Target Markets**: United States, Canada, Europe, Latin America (LATAM).
- **Brazil Discovery**: `NEW_DISCOVERY_BR = DISABLED`. Reject all new Brazilian leads. Existing Brazilian leads remain fully valid for updates, funnel advancement, follow-up, and closure.
- **Market Tiers**:
  - Tier A: US, CA, GB, IE, NL, CH, DE, AT, DK, SE, NO
  - Tier B: ES, CL, MX, PA, CR, UY, PT
  - Other countries permitted only on explicit user request.
- **Market Metadata**: `country`, `locale`, `currency`, `phoneCountryCode`, `marketTier`. Locale is derived from country evidence, not language alone.

## 15. Universal Full-Width Hero Media Plane & Source-Neutral Nav Policy (V3.2)

- **Version Marker**: `heroMediaPolicyVersion: 1` is strictly required for all new or actively regenerated sites. Older published sites without this marker remain grandfathered.
- **Full-Width Geometry**: The hero visual media plane must span >= 98% of the hero/viewport width on both desktop and mobile.
- **Derived Structure**: DOM structure must evaluate to `FULL_BLEED` or `LAYERED`. Structure `SPLIT` triggers deterministic FAIL.
- **Video Hero Standards**: Video must have `autoplay`, `muted`, `playsinline`, `loop`, and `poster`. Decorative video must have no `controls` or audio dependency. `prefers-reduced-motion: reduce` must disable video and show the full-width poster.
- **Local Media Vendoring**: External Aura CDN URLs in HTML trigger deterministic FAIL. All media must be locally vendored in `assets/`.
- **Source-Neutral Navigation**: Navbar links must never display vendor/source names (e.g. `Google Reviews`). Use generic labels (`Reviews`, `Testimonials`, `What People Say`). Vendor attribution belongs strictly inside section content.


### Component Research First (canonical, 2026-11-30)

Before implementing or materially redesigning ANY major section in any niche or engine, research BOTH 21st.dev and React Bits. Design direction and evidence safety remain authoritative: libraries supply interaction patterns, not site identity. Custom-first is superseded by research-first; use a custom implementation only after documenting why shortlisted patterns are unsuitable. Use public catalog research when MCP is unavailable; record actual attempts, query, source URL, results or observed unavailability, and a hash-bound evidence file. No paid retrieval without authorization. A provider outage is not a silent waiver; independently review the documented fallback. Do not copy code without confirmed commercial-use rights and attribution where required.

For every section category (hero, navigation, products_menu, gallery, services, testimonials, section_transitions, cta, other), record both provider searches, candidate names/URLs and assessments, adapt/custom decision and rationale; nonapplicable optional sections require a reason. Core hero, navigation, transitions and CTA cannot be skipped. The Engine C v4 review run requires a componentResearch path/SHA-256 reference to the v1 report at INDEPENDENT_DESIGN_DIRECTION, bound to the immutable source manifest, before implementation. Legacy v3 runs are not upgraded retroactively; start a new v4 run for material redesign. For new site review manifests set componentResearchPolicyVersion=1 and componentResearch={path,sha256} relative to review folder; active regeneration requires this evidence. Use the same research rules in all engines. Research evidence is structural, not proof of genuine browsing; independent review checks truthfulness, applicability, licenses, accessibility, mobile behavior, performance and reduced motion. Native code adaptation remains preferred over runtime dependency bloat. Existing previews are not retrospectively marked compliant.


### Decorative hero video controls (owner rule)

Never add a visible Play film, Pause film, Resume film or Replay film button, native video control bar, or similar media-player chrome to a decorative website hero. Keep the hero focused on business content and primary CTA. Use muted inline playback, appropriate responsive assets, offscreen pause, static failure/reduced-motion fallback and a deliberate ending. Do not add an endless autoplay loop merely to compensate for removing the button. This rule does not apply to intentionally user-controlled content videos or accessibility controls outside the decorative hero. Before public release, independently check applicable accessibility requirements for automatically moving content (including WCAG 2.2.2); if necessary use an accessible site-level motion preference or a shorter/static treatment rather than restoring hero film chrome. Do not claim reduced-motion support alone establishes WCAG compliance.


### Design agnosticism and CRM-wide visual history (canonical)

Standardize capabilities and safety, never aesthetics. Generate three genuinely divergent, business-specific visual concepts from business evidence and functional requirements, not past lead HTML/CSS, templates, fixed style categories or inherited design tokens. No default editorial, cinematic-dark, serif-luxury, bento, industrial-condensed, or any other aesthetic. Required full-viewport hero motion and responsive functionality are capabilities, not stylistic prescriptions. Do not treat the examples in older skills as preferred aesthetics. Preserve approved functional logic, evidence, rights controls and media assets without inheriting their surrounding layout.

Use the active CRM as source of truth: inventory all leads with generated candidate_url, live_url or urlNova, regardless of status (including unpublished proposals, lost and contacted leads). Reconcile distinct URLs, include desktop/mobile screenshots of actual website (not a proposal wrapper or missing media), and observed interaction evidence. Existing local checkouts are preliminary until linked to the exact CRM version; no generic registry or last-five-only sampling. Previous sites are negative references for the independent judge, never input templates for the visual generator. Compare each of three concepts against every recorded CRM website, and each candidate pair against each other, across hero composition, typography, palette, layout geometry, section sequence, navigation and motion language. Require substantive structural differences and concrete observations; recoloring, font swaps, or more animations do not count as new direction. If an actual reference cannot be accessed or observed, record the blocker and do not invent a PASS. Do not bypass preview access restrictions.

New Engine C review runs use schema v5. INDEPENDENT_DESIGN_DIRECTION requires a crmDesignHistory path/SHA-256 reference with a complete fresh active-CRM inventory (all lead rows, totalLeads, observedAt, complete=true, source=active_crm_read_only), hash-bound actual desktop/mobile PNGs plus interaction witness per distinct prior site URL, all A/B/C desktop mocks bound to prior candidate stage, mobile visuals, seven-dimension per-site and pairwise comparisons, independent reviewer ID, and explicit no-prior-baseline mode. The structural validator is not a visual judge and cannot prove truthfulness or inventory completeness independently; the reviewer must inspect actual CRM provenance, screenshots and motion evidence. Legacy runs remain readable but material redesigns start v5. Other engines follow the same authoring rule; their older deterministic gates are not automatically equivalent to v5. After the independent direction is selected, research both component catalogs and adapt only suitable patterns. Recheck implemented desktop/mobile visuals against the selected concept and CRM history before release. No publication implied.


### Image-first candidate gate (mandatory)

Engine C must generate three original full-page visual concepts directly with an image-generation model in independent contexts, before any website implementation code is authored. No code-rendered screenshots, prior HTML/CSS or prior lead aesthetic reference may serve as candidates. The V5 ENGINE_C_CANDIDATES stage requires generationMethod=image-model, baselineMode=business_sources_only_no_prior_layout_or_css, distinct hash-bound generationContext files, original desktop PNG and original mobileMock path/SHA-256 for each candidate. Six image hashes and three context hashes must be distinct. The independent CRM comparison binds the original desktop and mobile bytes; select before component discovery and implementation. The gate verifies evidence structure, not the authenticity of image generation or temporal sequence; a real independent reviewer must validate these. Historical HTML studies cannot be relabeled. Selected image is the visual parity reference, not DoubleX, On The Spot or any past lead. Historical experiment configs are not valid new lead generation briefs.
