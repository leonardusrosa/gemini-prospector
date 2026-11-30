# Prospector Agent Contract

This repository is agent-agnostic. The canonical Prospector rules, evidence model, QA gates, CRM, deploy flow, and site-generation behavior live in the repository and must not depend on one vendor-specific agent runtime.

Any capable CLI/IDE agent may operate Prospector when it can read/write files, execute commands, and satisfy the required runtime capabilities for the requested task.

## 1. Canonical entry order

Before changing a site, workflow, rule, or gate, read:

1. `prospector-de-sites/skills/repository-policy/SKILL.md`
2. `prospector-de-sites/skills/agent-runtime/SKILL.md`
3. the task-specific skills under `prospector-de-sites/skills/`
4. the current runtime adapter under `prospector-de-sites/adapters/`

Do not duplicate canonical rules inside an agent-specific configuration file. Adapters only explain how a runtime exposes filesystem, shell, MCP, browser, image, GitHub, Vercel, and other capabilities.

## 2. Capability negotiation is mandatory

At the beginning of a new runtime/session, run:

```bash
python prospector.py doctor --agent <agent>
```

Supported labels are convenience hints only:

```text
generic
antigravity
codex
claude-code
opencode
hermes
```

An unlisted CLI uses the `generic` adapter.

The static doctor does not prove live connectivity. The active agent must separately probe runtime-only capabilities before relying on them.

Probe when relevant:

- Prospector CRM MCP
- browser / Playwright
- OpenDesign MCP
- image generation or editing
- GitHub authentication
- Vercel authentication
- Gmail / Calendar / other connected services

Never report PASS merely because a binary, config file, or MCP definition exists.

## 3. Portable MCP handoff

Generate a local absolute-path MCP handoff with:

```bash
python prospector.py setup --agent <agent> --workspace <workspace>
```

This creates ignored local files:

```text
.prospector/runtime.json
.prospector/mcp.generated.json
```

The active CLI imports `mcp.generated.json` using its own native MCP configuration mechanism.

The repository must not hard-code one user's home directory, IDE install path, daemon path, API key, or workspace path into canonical rules.

## 4. Core vs adapter responsibilities

### Prospector Core owns

- factual research policy
- evidence and provenance rules
- Google review integrity
- OpenDesign direction contract
- expert hero invariants
- conversion rules
- outreach approval rules
- CRM semantics
- static/autonomous QA
- browser QA requirements
- deployment gates
- client CMS/editor rules

### Runtime adapters own only

- how the current agent discovers skills/instructions
- how it imports MCP servers
- how it invokes browser tooling
- how it accesses image generation
- how it accesses GitHub/Vercel or other credentials
- runtime-specific command syntax

If an adapter conflicts with a canonical skill, the canonical skill wins.

## 5. Required baseline capabilities

A runtime can operate Prospector Core when it has:

```text
filesystem read/write
shell/command execution
Python 3
```

For the normal full workflow, also prefer:

```text
Node.js + npx
Git
MCP client
browser/Playwright
GitHub access
Vercel access
```

Optional capabilities have fail-closed or documented fallbacks.

Examples:

- no native image generation -> use verified existing assets or canonical hero templates; do not invent a real expert/facility image
- no OpenDesign MCP -> record the explicit unavailable state and use the documented design fallback
- no browser -> do not claim Browser QA PASS
- no GitHub/Vercel credentials -> prepare artifacts locally but do not claim deployment

## 6. Agent-neutral execution rules

Do not assume:

- `~/.gemini/`
- `.claude/`
- Codex-specific paths
- Antigravity plugins
- one specific MCP config location
- one specific image model/provider
- one specific browser implementation

Vendor-specific integrations may exist, but they are adapters, not repository truth.

When a task can be completed by a repository script or deterministic gate, prefer that over an agent's prose judgment.

## 7. Frontend Design Governance — GPT-Taste as Creative Director

### 7.1 Design Authority: GPT-Taste = Creative Director / Frontend Design Owner

`gpt-taste` is the sole creative director and art director of prospect-site frontend design.

GPT-Taste owns:
- 3 structural concepts generated before any code (differing in structure/layout, not just color/copy)
- selection of 1 chosen concept
- visual direction, composition, layout architecture, hierarchy, typography, density/whitespace
- signature module selection and review-section presentation
- visual personality, cinematic pacing, anti-template/anti-AI-slop judgment

Pre-code requirement:
No code may be written before a recorded decision:
```text
GPT_TASTE_DESIGN_DECISION: PASS | PASS_AFTER_DIRECTION_CHANGE | BLOCKED_SKILL_UNAVAILABLE
```

Post-browser-QA requirement:
After implementation and browser QA, GPT-Taste inspects the actual build:
```text
GPT_TASTE_IMPLEMENTATION_REVIEW: PASS | PASS_AFTER_CHANGES | BLOCKED_SKILL_UNAVAILABLE
```

If GPT-Taste is unavailable: STOP. Never fabricate a fallback PASS.

### 7.2 OpenDesign Status: Legacy Only

OpenDesign is no longer part of the production site-generation workflow for schema v3+ sites.
Retained only for backwards compatibility with legacy schema v2 manifests. Future sites do not generate `DESIGN.md` or OpenDesign artifacts.

### 7.3 Cinematic & Distinctive Design Objective

Target:
- Distinctive, cinematic when useful, conversion-clear, mobile-safe, fast, anti-template.
- Choose the visual vocabulary independently from business evidence; no preferred aesthetic or recurring composition.
- Avoid default cookie-cutter repetition: hero -> intro -> 3 service cards -> reviews -> map -> contact.
- Motion rules: no motion for motion's sake; respect `prefers-reduced-motion`, accessibility, and zero layout shift.

### 7.4 Design DNA & Diversity Enforcement

Every new site records 7 design DNA fields:
1. `heroGrammar`
2. `paletteFamily`
3. `typographyCharacter`
4. `layoutGrammar`
5. `motionLanguage`
6. `reviewTreatment`
7. `signatureModule`

Before build, compare actual desktop/mobile visual concepts and interaction evidence against the complete active CRM generated-site inventory:
```text
DESIGN_DIVERSITY: PASS | NEEDS_DIRECTION_CHANGE
```
If a repeat look is detected, GPT-Taste must alter structural direction.

### 7.5 Signature Module Requirement

Every new site version must implement at least one interactive or high-impact signature module:
```text
SIGNATURE_SECTION: PASS | FAIL
type: [slider | visual-compare | service-finder | calculator | map-explorer | gallery-explorer | timeline | visualizer | interactive-matrix | interactive-story]
purpose: [user value explanation]
evidenceSafety: [confirmed safe / no unsupported claims]
```
Required HTML hook:
```html
<section data-role="signature-section" ...>
```
Healthcare safety invariant: no fabricated medical outcomes or clinical guarantees. Visualizers must be marked illustrative unless directly backed by source evidence.

### 7.6 Design Resource Registry & Provenance

External UI assets (Aura compositions, 21st.dev components, Preline primitives) are raw material, never the design owner.
External libraries cannot set site direction.
Priority: 21st.dev + React Bits research -> brand-specific selection -> native adaptation or justified custom -> complementary resources.
Every reused resource must log provenance with verified commercial use:
```text
RESOURCE_PROVENANCE:
source: [aura | 21st | preline | custom]
sourceUrl: [url]
license: [license name]
commercialUse: CONFIRMED
attribution: [text or null]
adaptationMode: [ADAPT_TO_VANILLA | USE_DIRECTLY | REFERENCE_ONLY]
```
If purely custom/native: `RESOURCE_PROVENANCE: NATIVE`. Unconfirmed commercial use BLOCKS.

### 7.7 Conflict Resolution Hierarchy

When skills or perspectives conflict, authority resolves strictly in this order:
```text
FACTUAL/EVIDENCE SAFETY > GPT-TASTE DESIGN DIRECTION > /COPYWRITING-MARKETING > /IMPECCABLE
```
Evidence remains sovereign over all creative and copy choices.

### 7.8 Universal Full-Width Hero Media Plane & Media Invariants (V3.2)

1. **Universal Hero Geometry Invariant**:
   - For every site with `heroMediaPolicyVersion >= 1`, the visual media plane must span full width on both desktop (>= 98% hero/viewport width) and mobile (>= 98% hero/viewport width).
   - Forbidden default: split text | framed-image card, portrait-card, boxed video, or inset visual panel.
   - Derived structure must be `FULL_BLEED` or `LAYERED`. Structure `SPLIT` triggers deterministic FAIL.
   - Text may appear overlaid over media, beside subject in same media plane, lower portion, corner, layered, or asymmetric.

2. **Media Type Priority**:
   - Verified expert exists: prefer REAL EXPERT IMAGE unless verified expert video is available and GPT-Taste judges it better.
   - No verified expert: prefer VIDEO.
   - Sourcing hierarchy: 1. verified 1st party video -> 2. video bundled with selected hero/template -> 3. Aura Assets video -> 4. other licensed video -> 5. verified 1st party image -> 6. template image -> 7. Aura Assets image -> 8. other licensed image -> 9. generated media (last resort).
   - If GPT-Taste selects an Aura hero because its bundled video is integral, keep hero + media as ONE unified design unit.

3. **Aura Media Index & Selective Vendoring**:
   - Metadata recorded in `design-resources/aura/media-index.json`.
   - Inspection != download. `inspect-bundled-media` records metadata only.
   - `vendor-selected-media` runs ONLY when `sourceVerification=VERIFIED_SOURCE` AND `commercialUse=CONFIRMED` with valid license evidence (`licenseEvidenceUrl` or `licenseEvidenceRecord`). No automatic bulk media download.

4. **Media Provenance & Local Vendoring (V3.2.1 Fail-Closed)**:
   - External hero media requires: `HERO_MEDIA_SOURCE`, `HERO_MEDIA_SOURCE_PAGE`, `HERO_MEDIA_ORIGINAL_URL`, `HERO_MEDIA_TYPE`, `HERO_MEDIA_SOURCE_VERIFICATION`, `HERO_MEDIA_LICENSE`, `HERO_MEDIA_COMMERCIAL_USE`, `HERO_MEDIA_TEMPLATE_BUNDLED`, `HERO_MEDIA_ADAPTATION_MODE`, `HERO_MEDIA_LOCAL_PATH`.
   - Vendoring external media requires BOTH `sourceVerification=VERIFIED_SOURCE` and `commercialUse=CONFIRMED`. For Aura, `licenseEvidenceUrl` or `licenseEvidenceRecord` is mandatory.
   - If `UNVERIFIED_SOURCE` or `UNCONFIRMED`: must remain `REFERENCE_ONLY` with NO copied asset shipped in production.
   - Illustrative hero image `alt` must never claim real workshop/facility/clinic (e.g. use "Illustrative automotive paint correction scene"); real facility claims require verified first-party imagery.
   - Final production: NO Aura CDN dependency. Assets must be vendored locally into `assets/`. Original URL is provenance only. External Aura CDN URLs in HTML trigger FAIL.

5. **Video Technical Rules**:
   - Atmospheric decorative hero video requires: `autoplay`, `muted`, `playsinline`, `loop` (when appropriate), and `poster` attribute.
   - No audio dependency, no browser media controls.
   - Reduced motion (`prefers-reduced-motion: reduce`): VIDEO OFF, POSTER ON.
   - No-JS fallback: poster image must still render.
   - Mobile: video allowed when performant, otherwise poster, but hero remains full-width. Never fall back to framed media.
   - Video performance: gate outcomes (poster optimized, no CLS, no horizontal overflow, readable before video starts, mobile/reduced-motion fallback works).

6. **Source-Neutral Navigation**:
   - Navigation links must NEVER use vendor/source names (e.g. forbidden: "Google Reviews", "Google Maps Reviews", "Facebook Reviews", "Yelp Reviews").
   - Use generic navigation semantics: "Reviews", "Testimonials", "What People Say".
   - Factual source attribution belongs strictly inside section content.

7. **Versioning & Dynamic Grandfathering**:
   - `heroMediaPolicyVersion: 1` required for new or actively regenerated sites.
   - Older published sites remain grandfathered ONLY while untouched.
   - If an old site is actively regenerated later (e.g. `activeRegeneration: true`, `status: redesenhado`), `heroMediaPolicyVersion = 1` becomes strictly required.
   - Future schema v3+ sites missing this marker trigger FAIL.

8. **Public-Site Meta Label Ban & Hero Eyebrow Rule**:
   - Public prospect sites must read like finished websites.
   - NEVER show prospecting, internal production, or process labels in visible site UI.
   - Forbidden labels include: `Private Website Concept`, `Website Concept`, `Private Preview`, `Demo Site`, `Website Mockup`, `Mockup`, `Prototype`, `Official Website Concept`, `Digital Presence Concept`, `Workshop Concept`, `Prospect Site`, `Sample Website`, `Prepared for...`, `Built for...`, `AI-generated concept`.
   - Applies to all visible UI: hero eyebrow, hero badges, navbar, top bar, announcement bar, footer, CTA labels, and floating labels.
   - **Hero Eyebrow Rule**: Must be factual business/location/service info (e.g. `Addison, Texas`, `Auto Detailing • Addison, TX`) or omitted entirely. Never invent unverified hype (`premium`, `award-winning`, `trusted`, `leading`, `#1`, `luxury`, `expert`, `certified`).
   - **Proposal Exception**: Sales proposals (`proposta.html` / `proposal.html`) are explicitly sales artifacts and may include `Website Concept for [Business]` and `Private Preview`. Must remain `noindex, nofollow`.

9. **Public Review Source Label Ban & Neutral Labeling**:
   - Public website UI must NEVER expose review platform or vendor branding.
   - Forbidden visible labels: `Google`, `Google Rating`, `Google Reviews`, `Google Maps`, `Google Maps Reviews`, `Facebook Reviews`, `Yelp Reviews`, `Tripadvisor Reviews`, `Trustpilot Reviews`.
   - Scope: hero badges, hero stats, navbar, section headings, section eyebrow, CTA, footer, trust strip, floating labels, and review cards.
   - Source-neutral replacements required:
     - Hero badges / stats: `4.9 ★` / `Rating`, `268` / `Reviews`, `Addison, TX` / `Location` (or `4.9 / 5` / `Public Rating`, `268` / `Public Reviews`).
     - Review section eyebrow: `REVIEWS`.
     - Review section heading: `WHAT PEOPLE ARE SAYING` (or generic equivalent).
     - Review section description: `Selected public reviews associated with the business profile.`
     - Review card tags: `Public Review`.
   - **Internal Provenance Preserved**: Exact source platform (e.g. Google Maps Place Profile, verified review IDs, URLs, author names) remains strictly recorded internally in `review-manifest.json`, evidence files, `design-read.md`, internal QA, CRM, and proposals (`proposta.html`).
   - **Deterministic Gate**: Fails on `google`, `google maps`, `facebook reviews`, `yelp`, `tripadvisor`, `trustpilot` when used as review-source branding in visible copy or review UI. Unrelated business facts (e.g. Google Maps directions embed, official Facebook profile link in footer) do not fail unless in review/rating UI.

10. **Service Claim Traceability & Claim-Granularity Invariant (V3.2.2)**:
   - A broad verified service category does NOT authorize invented procedure details, equipment, materials, or results/outcomes:
     ```text
     verified broad service category != verified procedure details != verified equipment != verified materials != verified result/outcome
     ```
   - Every service description proposition must be:
     - directly supported by verified evidence OR
     - conservative restatement of the verified category (e.g. `Headlight Restoration` -> `Headlight restoration services.`).
   - Forbidden unsupported expansions unless independently verified:
     - equipment: `professional tools`, `rotary buffers`
     - materials: `vehicle-safe formulas`, `satin dressing`, `leather conditioning`
     - procedures: `carpet extraction`, `surface decontamination`, `ultra-fine wet sanding`, `iron particle decontamination`
     - results/outcomes: `eliminates deep swirl marks`, `swirl elimination`, `show-car clear coats`, `restoring nighttime projection and road visibility`
     - facility workflows: `serviced on-site at our facility` unless on-site workflow is explicitly verified.
   - **Review Quote Exemption**: Real reviewer words inside review cards/quotes are exempted from penalization, but review quote facts cannot automatically become business-level service claims in headers, hero copy, or service descriptions.

11. **Hero Temporal Media Gate & Representation Separation (V3.2.3 Final Hardening)**:
   - A `<video>` element does NOT prove real video.
   - **Concept Scope (`HERO_TEMPORAL_MEDIA_GATE`)**:
     - Answers strictly: *"Is this genuinely temporal media?"*
     - Does NOT answer: *"Is this real footage of this business?"*
     - Business reality is governed separately by **`MEDIA_REPRESENTATION_PROVENANCE`**.
   - **Sampling Rules**:
     - Do not sample literal duration endpoint.
     - Sample temporal frames at: `0%`, `20%`, `40%`, `60%`, `80%`, and `last_decodable_frame`.
   - **Classifications & Verdicts**:
     - **PASS**:
       - `REAL_VIDEO` (authentic filmed footage with physical scene movement)
       - `GENUINE_GENERATED_TEMPORAL_VIDEO` (temporal generative video with independent fluid/matter evolution)
     - **FAIL**:
       - `STATIC_IMAGE_WITH_ZOOM` (Ken Burns digital scale)
       - `STATIC_IMAGE_WITH_SHAKE` (synthetic jitter / translation wobble)
       - `STATIC_IMAGE_WITH_PAN` (2D lateral pan over static image)
       - `NEAR_STATIC_SYNTHETIC_VIDEO` (residual variance < threshold or trivial noise)
     - **INCONCLUSIVE**:
       - Subtle physical movement, low-light footage, mostly static tripod footage, strong compression, global camera movement with uncertain residual motion.
       - `INCONCLUSIVE` does NOT auto-approve video. Requires fallback to `STATIC_POSTER`.
   - **Representation Safety Invariant**:
     - Temporal PASS does NOT authorize factual representation.
     - For any video, record separately: `representsActualBusiness`, `representsActualExpert`, `representsActualFacility`, `generated`, `source`, `rightsStatus`.
     - Generated temporal video: may pass temporal gate, but `representsActualBusiness = false` unless separately verified with first-party evidence. Never infer real shop/staff/equipment from generated footage.
   - **Pipeline Enforcement (`site-review` & `vercel-build`)**:
     - If manifest declares `heroMedia.type = 'video'`:
       - Missing `temporalAudit` => `FAIL`.
       - Verdict `FAIL` => `FAIL`.
       - Verdict `INCONCLUSIVE` => `FAIL` (requires static fallback poster).
       - Asset hash mismatch => `FAIL`.
     - Static image hero: gate not required (`PASS`).
   - **Asset Hash Binding**:
     - SHA-256 hash of media file is bound in `auditedAssetHash`.
     - Predeploy verifies current file hash matches audited hash. Mismatch => `FAIL`.
   - **Fallback Invariant**:
     - *Static premium image is preferred over fake cinematic motion.*
     - If candidate video fails or is inconclusive: fallback to authentic full-bleed static poster (`STATIC_POSTER`).

12. **Google Maps Image Reuse Governance (`GOOGLE_MAPS_IMAGE_REUSE`)**:
   - Evaluates whether imagery originating from or associated with a Google Maps business profile can be rehosted as a local static site asset.
   - **PASS Conditions** (at least one must be met):
     1. `CLIENT_OWNED`: Photo belongs to the business/client AND client authorizes website reuse.
     2. `GOOGLE_EMBED`: Image/content is displayed through an authorized Google Maps / embeddable mechanism with required attribution.
     3. `EXPLICIT_PERMISSION`: Original photographer/rightsholder granted reuse rights.
   - **Otherwise**:
     - `IDENTITY_PROVENANCE: PASS possible` (imagery may serve as business/facility research evidence).
     - `LOCAL_REHOST_RIGHTS: UNCONFIRMED` (downloading, vendoring into local `assets/`, or serving as a local production asset is BLOCKED).

13. **Hero Copy Density & De-Duplication Invariant (V3.3.3)**:
    - Evaluates the 5 hero layers: `EYEBROW_FACTS`, `HEADLINE_FACTS`, `SUPPORTING_COPY_FACTS`, `TRUST_FACTS`, and `CTA_FACTS`.
    - **Zero Duplication**: Repetition of the same material fact (city/location, aggregate rating, review count, phone number) across hero layers triggers deterministic `FAIL`.
    - If city is in eyebrow, it must not repeat in supporting copy.
    - If rating or review count is in trust metadata, it must not repeat in supporting copy.
    - If phone number is in CTA, it must not repeat in supporting copy.
    - **Single Compact Trust Line**: Trust metadata rendered as a single editorial line (e.g. `★ 4.9 / 268 Reviews`). No separate rating cards, stat boxes, pills, or badge clusters.
    - **Neutral Wording**: 'Public' is not required merely for neutrality; prefer `Rating`, `Reviews`.
    - **Natural Phrasing**: Omit awkward phrasing like 'Individual service by Wilson'. Use 'Detailing and paint correction by Wilson.' only when directly supported and non-duplicative.

## 8. Global Market Acquisition Policy

- Target Markets: United States, Canada, Europe, Latin America (LATAM).
- **Brazil Discovery**: `NEW_DISCOVERY_BR = DISABLED`. Reject all new Brazilian leads.
- Existing Brazilian leads remain valid for updates, funnel advancement, follow-up, and closure.
- Market Tiers:
  - Tier A: US, CA, GB, IE, NL, CH, DE, AT, DK, SE, NO
  - Tier B: ES, CL, MX, PA, CR, UY, PT
  - Other countries permitted only on explicit user request.
- Stored market metadata: `country`, `locale`, `currency`, `phoneCountryCode`, `marketTier`. Locale is derived from country evidence, not language alone.

## 9. Outreach and Irreversible Actions

Zero outreach without explicit user authorization. No messages or calls may be sent automatically.
Changing CLI/agent does not weaken human-approval requirements.

## 10. Mandatory Specialist Reviews: /impeccable and /copywriting-marketing

### 10.1 `/impeccable`: Bounded Execution QA

Reviews craft after implementation: spacing bugs, overflow, crop, contrast, focus/hover states, tap targets, alignment, and responsive craft.
Does NOT art-direct or redesign. If design direction is fundamentally broken: `ESCALATE_TO_GPT_TASTE`.

### 10.2 `/copywriting-marketing`: Bounded Message & Conversion Review

Reviews customer-facing copy, headline hierarchy, CTA wording, persuasion, and jargon removal.
MUST NOT invent new unsupported business, medical, operational, or relational propositions.

### 10.3 Factual Re-Check & Semantic Claim Audit

`FACTUAL_RECHECK` executes a semantic claim audit after copy edits:
1. Extract all added or modified assertions.
2. Classify as `SUPPORTED`, `NONFACTUAL_UI_COPY`, or `UNSUPPORTED`.
3. Any `UNSUPPORTED` claim causes immediate `FACTUAL_RECHECK: FAIL` and `SEMANTIC_CLAIM_AUDIT: FAIL`.

## 11. Canonical 19-Step Publish Sequence

No lead may advance to `publicado` in CRM before all steps pass:
1. Evidence collection & verification
2. GPT-Taste: 3 diverse structural concepts
3. GPT-Taste: concept selection & rationale
4. Design DNA recording + diversity check
5. Signature module selection & safety check
6. Resource registry lookup (if applicable)
7. Implementation / build
8. Browser QA
9. GPT-Taste implementation review
10. GPT-Taste corrections (if required)
11. `/impeccable` execution review
12. Impeccable corrections (if required)
13. `/copywriting-marketing` review (enforcing `hero-copy-density` de-duplication)
14. Copywriting corrections (if required)
15. Semantic + factual recheck
16. Deterministic gates (including `hero_copy_density_gate`) + proposal QA
17. Vercel build + deploy
18. Live QA
19. Local CRM promotion to `publicado`

## 12. Pipeline Reporting Format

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

## 13. New runtime support

To support another CLI:

1. use `generic` first;
2. verify capability probes;
3. only add a dedicated adapter when the runtime needs special setup;
4. never fork or copy canonical skills merely to fit the new CLI;
5. keep runtime-specific files under `prospector-de-sites/adapters/` or ignored local config.

The target architecture is one Prospector Core, many thin runtime adapters.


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


### GPT-Taste creative direction for image-first Engine C (mandatory)
Read the real installed gpt-taste skill and the project-specific `prospector-de-sites/skills/engine-c-taste-adapter/SKILL.md` before image generation, at independent design selection and at post-browser visual parity review. The adapter explicitly overrides aesthetic prescriptions, not craft standards. No fixed typography, bento, AIDA, random style selection, mandatory GSAP, stock placeholders or prior-lead baseline. New v5 stages fail closed without actual skill path/hash and adapter evidence, independent reviewer decisions and concrete witnesses. This takes precedence over the legacy portable-critic substitution for Engine C v5 only. No implementation before a real selected image and independent taste judgment. No claim of automatic visual judgment by the structural gate.


### Phase-aware CRM motion review (report schema v2)

Static image-first mockups cannot demonstrate executed animation. For a phase-aware CRM history report (schemaVersion 2), require all six static dimensions for each exact CRM lead/URL and candidate pair, at least three distinct static dimensions including hero/layout/section structure, original image hashes, independent visual review, candidate-specific hash-bound proposed motion intent, and explicit motionBasis=proposed_not_runtime_verified plus concrete motionObservation. Use verdict STATIC_DISTINCT_RUNTIME_PENDING and report motionStatus=PENDING_BROWSER_REVIEW; this is not observed motion clearance. Static unknowns and insufficient structural differences still block. Legacy schemaVersion 1 remains unchanged.

The browser stage must then bind the approved history, selected winner, CMS-approved HTML SHA, desktop/mobile screenshot witnesses, observed native playback, reduced-motion and interaction-feedback evidence, plus an independently reviewed actual motion comparison for every exact CRM URL. Missing or unobserved historical motion blocks final clearance. Evidence of no motion is not the same as no observation; inspect actual historical behavior and document limitations. Browser GPT-Taste review and final release gates remain mandatory. Never infer runtime success from a static image or re-label an incomplete independent verdict. Corrected image derivatives must be reviewed and bound separately; they cannot replace the original independent candidates silently.
