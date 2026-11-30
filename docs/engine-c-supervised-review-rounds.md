# Engine C supervised autonomous-build protocol — review rounds v1

**Status:** isolated local QA implementation; not a live site-generation executor.
This is a code handoff contract for browser/vision/code agents. It does not run
an LLM, log into social media, build or deploy a site, mutate CRM, call Telnyx,
schedule a job, send outreach, or approve Preview by itself.

## What exists

- The Prospector international research planner
  (prospector-de-sites/automation/site_research.py) inventories possible
  official website/social sources while keeping all social identity and
  media rights unverified until actual browser/human evidence is collected.
- Engine C from the prospector-sites Dallas experiment proposes three
  divergent, image-first layouts, evaluates them, selects a winner and converts
  that winner to a responsive static site.
- The **new bridge** (prospector-de-sites/automation/engine_c_bridge.py)
  recomputes the selected winner from all three weighted scores/hard gates,
  hashes actual mock images and rejects missing generation/reviewer context
  separation in evaluations.
- The **new protocol** (prospector-de-sites/automation/site_review_rounds.py)
  gives each lead nine explicit gates, stale artifact and witness protection,
  an independent reviewer identity requirement, two correction rounds per gate,
  an atomic, local-only state receipt, and a terminal human Preview decision.

The local review protocol returns only PROTOCOL STATES. Evidence files and
fresh reviewer identity fields are necessary but never sufficient to prove
that a person or independent visual model really inspected the content.
Live browser, factual, media-rights and creative evidence must be
independently observed; never treat a self-authored JSON PASS as authority.

## Stage order

1. FACTS_AND_IDENTITIES: direct business identity, correct location,
   services, site classification and source references.
2. MEDIA_RIGHTS_AND_RELEVANCE: actual business-owned media, exact original
   source, documented commercial reuse rights, semantic suitability.
3. ENGINE_C_CANDIDATES: exactly A/B/C with different source-image SHAs,
   each bound to its generation identity and the source manifest SHA.
4. INDEPENDENT_DESIGN_DIRECTION: verified Engine C selector decision,
   recomputed hard gates, all mock/image hashes and fresh evaluator context.
5. HERO_MOTION_MANUAL_APPROVAL: Full-viewport hero video on desktop
   and mobile for EVERY niche. Requires Flow plan after design selection,
   four source-hashed start/end frames, independent 16:9 + 9:16 videos
   (5-10 seconds), credit-cost ledger (four frames + two videos + up to
   two retries), browser/motion QA, and a signed authenticated HUMAN
   approval receipt bound to exact media hashes. Without approval, site
   implementation and publication remain blocked.
6. IMPLEMENTATION_AND_RESPONSIVE: code and layout from the selected visual
   candidate, responsive design, accessibility and valid contact links.
7. CLIENT_CMS_COMPATIBILITY: full static HTML source and SHA, verified
   through the canonical AutoCORA CMS structural compatibility check.
   Provisioned tenant login/edit/draft/publish/rollback runtime smoke is
   a separate mandatory prerequisite for client delivery.
8. BROWSER_VISUAL_AND_INTERACTIONS: real desktop (>=1000 px) and mobile
   (320–600 px) PNG screenshots plus independently observed interactions,
   no horizontal overflow and zero page errors. If preview-only business
   images lack reuse checks, a protected recipient-only URL plus real
   independent HTTP privacy/noindex probes are mandatory.
9. FACTUAL_AND_CONVERSION_RECHECK: real deterministic site-review gate
   exit/log hash and renewed source-backed factual/commercial checks.

When every stage has independently observed PASS_REVIEWED, the run becomes
AWAITING_HUMAN_PREVIEW. It **never** becomes production-authorized.
The review protocol now uses schemaVersion=5; legacy v1/v2 local runs cannot
be silently upgraded to skip Client CMS compatibility. They must be
restarted as new isolated runs. CMS tenant provisioning and actual authenticated
edit/draft/publish/rollback are still required for final client handoff.
Preview publication itself remains a separate capability/policy decision.

## Correction loop

Every FAIL yields NEEDS_CORRECTION for that stage and a targeted corrective
task for a code/vision agent. New artifact bytes are mandatory. A correction
increments the stage round counter. Following exactly two corrections, a third
FAIL becomes BLOCKED and requires an operator decision. Changes invalidate
the previous SHA-bound review. On every CLI action the **entire previous
chain** of source, artifact, report, and witness hashes is checked again.

This prevents accidental drift and unsupported re-use of an old PASS across
a new screenshot or candidate implementation, even if a local script reports
success. It does not cryptographically authenticate who submitted a report.

Only one writer may update a run at a time. A stale .lock requires manual
process diagnosis rather than automatic unsafe lock stealing.

## Engine C evaluator contract (new experiments)

For candidate X in A/B/C, maintain separate image outputs at:

    mocks/candidate-x.png
    evaluations/candidate-x.json

Every evaluation JSON retains the canonical hard_gates/scores fields and adds:

    provenance:
      generatorId: named distinct generator/executor
      evaluatorId: distinct independent design judge
      generationContextSha256: hash of the generation prompt/context bundle
      evaluationContextSha256: different hash of clean evaluation context
      mockSha256: SHA256 of exact candidate image bytes

The selector decision continues to use the canonical
scripts/engine-c-select.mjs. Do not change its weighting or hidden task
constraints. The bridge independently recomputes eligibility and winner
without modifying the experiment. All three hard-gate sets must be truthful
and evaluated by a fresh independent context; a distinct string alone is
not proof of independence.

Legacy Dallas experiment:
- Its deterministic winner C is reproducible (C score 90.5).
- Its older evaluation files lack the new provenance fields. The bridge
  correctly returns BLOCKED pending independent re-evaluation and evidence.
- **Do not fabricate provenance retrospectively**; retain legacy output as
  historic evidence, and independently rerun evaluation when required.

## Local CLI and ignored receipts

First create/update the actual factual/media evidence manifest with
Remote Desktop/browser research. Public social profile URLs are NOT
permission to download/re-host media. Bind every claimed approved image
to its exact verified official profile and independent rights record.
Keep source manifests and generated prospect data under .prospector/.

Then, from the canonical repository root:

    python prospector-de-sites/automation/site_review_rounds.py init --research .prospector/pilot/site-research.json --run .prospector/pilot/review-run.json

Inspect:

    python prospector-de-sites/automation/site_review_rounds.py status --run .prospector/pilot/review-run.json

Per stage, a code/vision agent writes a JSON artifact containing:
schemaVersion=1, exact stage name, sourceManifestSha256 and stage-specific
payload, then an independent review agent writes a JSON report with exact
artifactSha256, reviewerId, verdict and nonempty observations pointing to
real existing evidencePath + evidenceSha256 witnesses.

    python prospector-de-sites/automation/site_review_rounds.py submit --run .prospector/pilot/review-run.json --stage FACTS_AND_IDENTITIES --artifact .prospector/pilot/facts.json --author implementation-agent
    python prospector-de-sites/automation/site_review_rounds.py review --run .prospector/pilot/review-run.json --report .prospector/pilot/facts-independent-review.json

The system never interprets an operator ID string as a signed identity or
uses it to authorize publication. Every stage of true autonomous generation,
image/visual evaluation and correction requires its own connected agent
executor; this repository code only defines and enforces the safe handoff.

## What an agent executor still must provide

- A source-observing Remote Desktop/browser adapter (public sites only to
  begin with), with explicit site identity checks and no social login
  bypass, CAPTCHA evasion, mass media download or outreach.
- An image-capable design generator able to create three divergent mockups
  from a verified source brief (not site-wide template copies).
- An independent evaluator running with fresh context, with original image
  pixels available (mock screenshots are not sufficient through text alone).
- A code builder and correction agent, limited to the exact requested
  site worktree and with external network/file changes separately guarded.
- A browser QA adapter producing real screenshot files, page-error/overflow
  observations and source-verifiable claims before recording PASS.
- A final operator Preview process. Production publication and all contact
  activity remain separate, manual releases.

## QA

    python test_engine_c_bridge.py
    python test_site_review_rounds.py
    python test_market_scope_and_site_research.py
    python test_site_automation_pilot.py

All tests are synthetic and offline. No fixture or local PASS establishes
permission for international outbound voice calling, copyright reuse or
production website publication.

## New owner decisions: verticals, CMS and internal-only imagery

See docs/cms-owner-preview-and-priority-niches.md. Prioritize restaurants,
pizzerias, cafes and clinics/dentistry across US/Canada/Europe. Use static
HTML/CSS/JS by default because the existing Client CMS edits and persists
complete HTML. Clinical advertising/patient imagery needs extra local review.
A verified, identity-linked brand image with unconfirmed reuse rights may be
used for a genuinely access-protected owner-review-only preview. It may not
be silently copied into public site assets or deployed anonymously. The
independent browser step must prove recipient-only/noindex access before
any private media is exposed. A standalone static HTML file is not proof
that the client admin tenant has been provisioned.


## Motion approval (all niches, November 21 2026)

The product owner requires two completely separate Flow videos (16:9 desktop,
9:16 mobile) with four first/last image frames for every website. The
creative subject may use source-verified lead assets or independent,
brand-grounded, generated imagery, whichever makes the stronger tasteful
design. Do not fabricate a dentist, identifiable patient, owner, menu
product or clinic credential as if it were real.

Motion is decided by the engine for each variant, either a genuinely
seamless loop or a beautiful freeze-on-end. Reveals and physically
believable particle/ingredient bursts are allowed without a fixed effect
whitelist, provided they remain brand-appropriate and never impair
readability, safety or the CTA. Each hero must fill the viewport with
its own text-safe regions. Do not upscale/crop the desktop video to
masquerade as a mobile composition.

The standard budget is four stills, two clips, up to two total
regenerations (not two per variant). The credit ledger must match actual
Flow charges and both user-authenticated profiles are addressed by
aliases only. The engine shall NOT store passwords or automate
quota-evasion/account creation. Human approval is mandatory before
implementation; independent model scoring is future-only and cannot
self-approve. Every hero must degrade safely to its poster for reduced
motion, failed autoplay, or slow network.

The stage gate is in `hero_motion.py` and runs in the *ninth-step*
v3 review protocol, between independent design and implementation. No
back-filling v2 runs; start new isolated v3 review. See
`docs/flow-hero-motion-contract.md` for source and output schemas.


### Design agnosticism and CRM-wide visual history (canonical)

Standardize capabilities and safety, never aesthetics. Generate three genuinely divergent, business-specific visual concepts from business evidence and functional requirements, not past lead HTML/CSS, templates, fixed style categories or inherited design tokens. No default editorial, cinematic-dark, serif-luxury, bento, industrial-condensed, or any other aesthetic. Required full-viewport hero motion and responsive functionality are capabilities, not stylistic prescriptions. Do not treat the examples in older skills as preferred aesthetics. Preserve approved functional logic, evidence, rights controls and media assets without inheriting their surrounding layout.

Use the active CRM as source of truth: inventory all leads with generated candidate_url, live_url or urlNova, regardless of status (including unpublished proposals, lost and contacted leads). Reconcile distinct URLs, include desktop/mobile screenshots of actual website (not a proposal wrapper or missing media), and observed interaction evidence. Existing local checkouts are preliminary until linked to the exact CRM version; no generic registry or last-five-only sampling. Previous sites are negative references for the independent judge, never input templates for the visual generator. Compare each of three concepts against every recorded CRM website, and each candidate pair against each other, across hero composition, typography, palette, layout geometry, section sequence, navigation and motion language. Require substantive structural differences and concrete observations; recoloring, font swaps, or more animations do not count as new direction. If an actual reference cannot be accessed or observed, record the blocker and do not invent a PASS. Do not bypass preview access restrictions.

New Engine C review runs use schema v5. INDEPENDENT_DESIGN_DIRECTION requires a crmDesignHistory path/SHA-256 reference with a complete fresh active-CRM inventory (all lead rows, totalLeads, observedAt, complete=true, source=active_crm_read_only), hash-bound actual desktop/mobile PNGs plus interaction witness per distinct prior site URL, all A/B/C desktop mocks bound to prior candidate stage, mobile visuals, seven-dimension per-site and pairwise comparisons, independent reviewer ID, and explicit no-prior-baseline mode. The structural validator is not a visual judge and cannot prove truthfulness or inventory completeness independently; the reviewer must inspect actual CRM provenance, screenshots and motion evidence. Legacy runs remain readable but material redesigns start v5. Other engines follow the same authoring rule; their older deterministic gates are not automatically equivalent to v5. After the independent direction is selected, research both component catalogs and adapt only suitable patterns. Recheck implemented desktop/mobile visuals against the selected concept and CRM history before release. No publication implied.


### Image-first candidate gate (mandatory)

Engine C must generate three original full-page visual concepts directly with an image-generation model in independent contexts, before any website implementation code is authored. No code-rendered screenshots, prior HTML/CSS or prior lead aesthetic reference may serve as candidates. The V5 ENGINE_C_CANDIDATES stage requires generationMethod=image-model, baselineMode=business_sources_only_no_prior_layout_or_css, distinct hash-bound generationContext files, original desktop PNG and original mobileMock path/SHA-256 for each candidate. Six image hashes and three context hashes must be distinct. The independent CRM comparison binds the original desktop and mobile bytes; select before component discovery and implementation. The gate verifies evidence structure, not the authenticity of image generation or temporal sequence; a real independent reviewer must validate these. Historical HTML studies cannot be relabeled. Selected image is the visual parity reference, not DoubleX, On The Spot or any past lead. Historical experiment configs are not valid new lead generation briefs.


### GPT-Taste creative direction for image-first Engine C (mandatory)
Read the real installed gpt-taste skill and the project-specific `prospector-de-sites/skills/engine-c-taste-adapter/SKILL.md` before image generation, at independent design selection and at post-browser visual parity review. The adapter explicitly overrides aesthetic prescriptions, not craft standards. No fixed typography, bento, AIDA, random style selection, mandatory GSAP, stock placeholders or prior-lead baseline. New v5 stages fail closed without actual skill path/hash and adapter evidence, independent reviewer decisions and concrete witnesses. This takes precedence over the legacy portable-critic substitution for Engine C v5 only. No implementation before a real selected image and independent taste judgment. No claim of automatic visual judgment by the structural gate.

Original image-model mobile mock dimensions are native raster canvas dimensions, not CSS viewport widths. Preserve original bytes; a portrait canvas with width 320-4096 px, height 500-8192 px and aspect h/w >= 1.4 is structurally eligible. Actual prior-site and implementation mobile browser screenshots retain the 320-600 CSS-width evidence requirement. Readability, full-page composition, responsive fidelity and provenance remain independent review requirements. Do not resize original images merely to pass the gate.


### Phase-aware CRM motion review (report schema v2)

Static image-first mockups cannot demonstrate executed animation. For a phase-aware CRM history report (schemaVersion 2), require all six static dimensions for each exact CRM lead/URL and candidate pair, at least three distinct static dimensions including hero/layout/section structure, original image hashes, independent visual review, candidate-specific hash-bound proposed motion intent, and explicit motionBasis=proposed_not_runtime_verified plus concrete motionObservation. Use verdict STATIC_DISTINCT_RUNTIME_PENDING and report motionStatus=PENDING_BROWSER_REVIEW; this is not observed motion clearance. Static unknowns and insufficient structural differences still block. Legacy schemaVersion 1 remains unchanged.

The browser stage must then bind the approved history, selected winner, CMS-approved HTML SHA, desktop/mobile screenshot witnesses, observed native playback, reduced-motion and interaction-feedback evidence, plus an independently reviewed actual motion comparison for every exact CRM URL. Missing or unobserved historical motion blocks final clearance. Evidence of no motion is not the same as no observation; inspect actual historical behavior and document limitations. Browser GPT-Taste review and final release gates remain mandatory. Never infer runtime success from a static image or re-label an incomplete independent verdict. Corrected image derivatives must be reviewed and bound separately; they cannot replace the original independent candidates silently.
