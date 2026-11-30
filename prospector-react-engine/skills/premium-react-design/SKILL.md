---
name: premium-react-design
description: Creative direction, component architecture, motion tokens, and design governance for Engine B (Next.js App Router + Motion + Tailwind).
---

# Premium React Design System (Engine B)

Engine B provides a high-fidelity, component-driven React architecture using Next.js App Router, Tailwind CSS, and Motion (`motion/react`), outputting pure static artifacts (`output: 'export'`).

---

## 1. Design Authority & Creative Direction (GPT-Taste)

`gpt-taste` is the creative director for prospect frontend design.
Before writing component code, 3 structural layout concepts must be defined:

Generate three genuinely divergent structural concepts from the business evidence; no predefined style categories.

Pre-code requirement:
- Select 1 structural concept and log selection rationale.
- Record `GPT_TASTE_DESIGN_DECISION: PASS`.

---

## 2. Design DNA (7 Canonical Fields)

Every site generated with Engine B records:
1. `heroGrammar`: Business-specific composition within required hero capability.
2. `paletteFamily`: Contextual, high-contrast, accessible HSL palette tokens.
3. `typographyCharacter`: Business-specific typography strategy; no preferred family.
4. `layoutGrammar`: Independent section composition, geometry and content sequence.
5. `motionLanguage`: Purposeful business-specific motion and interaction; no default motion vocabulary.
6. `reviewTreatment`: Source-neutral badges, verified text integrity, tactile cards.
7. `signatureModule`: Dedicated interactive micro-app (e.g. before/after slider).

---

## 3. Spacing System (8px Baseline Rhythm)

All spacing, padding, and layout margins strictly adhere to an 8px grid:
- `space-1` = 4px (micro adjustment)
- `space-2` = 8px (minimum inner padding)
- `space-3` = 12px (badge padding)
- `space-4` = 16px (card interior padding)
- `space-6` = 24px (card gaps, mobile section spacing)
- `space-8` = 32px (component separation)
- `space-12` = 48px (section sub-rhythms)
- `space-16` = 64px (major section padding)
- `space-24` = 96px (desktop section gutters)
- `space-32` = 128px (hero vertical breathing room)

---

## 4. Standard Motion Tokens & Physics

Motion in Engine B uses `motion/react` with unified physics constants:

```typescript
export const MOTION_TOKENS = {
  duration: {
    instant: 0.15,
    fast: 0.25,
    normal: 0.45,
    slow: 0.8,
    cinematic: 1.2,
  },
  ease: {
    standard: [0.25, 0.1, 0.25, 1.0],      // cubic-bezier standard
    outQuart: [0.165, 0.84, 0.44, 1.0],    // smooth decelerate
    inOutCubic: [0.645, 0.045, 0.355, 1],  // balanced transition
  },
  viewport: {
    once: true,
    amount: 0.2,
    margin: "0px 0px -50px 0px",
  },
} as const;
```

### Reduced-Motion Fallback Invariant
Every animated element must respect `prefers-reduced-motion`:
- Animations disable translations and scales (`opacity: 1`, `transform: none`).
- Video backgrounds switch to static poster fallback.
- Next.js and Motion `useReducedMotion()` hook or CSS media query `motion-reduce:transition-none` must be applied.

---

## 5. Component Resource Priority

When sourcing or assembling UI patterns:
1. **21st.dev + React Bits research**: Shortlist suitable interactions before authoring.
2. **Adapted patterns or justified custom Motion**: Build brand-specific components after discovery.
3. **Tailwind Primitives**: Unstyled accessible atomic building blocks.

*Pagedone or bloated third-party CSS libraries are strictly disabled.*

---

## 6. Evidence-Safety & Claim Granularity Invariants

Engine B enforces the identical factual guardrails as Engine A:
- **Broad Category vs Claim Expansion**:
  `verified broad category != verified procedure != verified equipment != verified materials != verified outcome`
  Descriptions must remain conservative unless explicitly verified by primary evidence.
- **Source-Neutral Reviews**:
  No visible third-party vendor labels (`Google`, `Google Maps`, `Yelp`, etc.) on public badges or headings.
- **Public Label Ban**:
  Forbidden visible labels: `Private Website Concept`, `Demo Site`, `Mockup`, `Prototype`, etc.
- **Punctuation Cleanliness**:
  No em-dashes (`—`/`–`) in public badge copy (e.g. use `Corrected Surface: Illustrative`).


### Component Research First (canonical, 2026-11-30)

Before implementing or materially redesigning ANY major section in any niche or engine, research BOTH 21st.dev and React Bits. Design direction and evidence safety remain authoritative: libraries supply interaction patterns, not site identity. Custom-first is superseded by research-first; use a custom implementation only after documenting why shortlisted patterns are unsuitable. Use public catalog research when MCP is unavailable; record actual attempts, query, source URL, results or observed unavailability, and a hash-bound evidence file. No paid retrieval without authorization. A provider outage is not a silent waiver; independently review the documented fallback. Do not copy code without confirmed commercial-use rights and attribution where required.

For every section category (hero, navigation, products_menu, gallery, services, testimonials, section_transitions, cta, other), record both provider searches, candidate names/URLs and assessments, adapt/custom decision and rationale; nonapplicable optional sections require a reason. Core hero, navigation, transitions and CTA cannot be skipped. The Engine C v4 review run requires a componentResearch path/SHA-256 reference to the v1 report at INDEPENDENT_DESIGN_DIRECTION, bound to the immutable source manifest, before implementation. Legacy v3 runs are not upgraded retroactively; start a new v4 run for material redesign. For new site review manifests set componentResearchPolicyVersion=1 and componentResearch={path,sha256} relative to review folder; active regeneration requires this evidence. Use the same research rules in all engines. Research evidence is structural, not proof of genuine browsing; independent review checks truthfulness, applicability, licenses, accessibility, mobile behavior, performance and reduced motion. Native code adaptation remains preferred over runtime dependency bloat. Existing previews are not retrospectively marked compliant.


### Decorative hero video controls (owner rule)

Never add a visible Play film, Pause film, Resume film or Replay film button, native video control bar, or similar media-player chrome to a decorative website hero. Keep the hero focused on business content and primary CTA. Use muted inline playback, appropriate responsive assets, offscreen pause, static failure/reduced-motion fallback and a deliberate ending. Do not add an endless autoplay loop merely to compensate for removing the button. This rule does not apply to intentionally user-controlled content videos or accessibility controls outside the decorative hero. Before public release, independently check applicable accessibility requirements for automatically moving content (including WCAG 2.2.2); if necessary use an accessible site-level motion preference or a shorter/static treatment rather than restoring hero film chrome. Do not claim reduced-motion support alone establishes WCAG compliance.


### Design agnosticism and CRM-wide visual history (canonical)

Standardize capabilities and safety, never aesthetics. Generate three genuinely divergent, business-specific visual concepts from business evidence and functional requirements, not past lead HTML/CSS, templates, fixed style categories or inherited design tokens. No default editorial, cinematic-dark, serif-luxury, bento, industrial-condensed, or any other aesthetic. Required full-viewport hero motion and responsive functionality are capabilities, not stylistic prescriptions. Do not treat the examples in older skills as preferred aesthetics. Preserve approved functional logic, evidence, rights controls and media assets without inheriting their surrounding layout.

Use the active CRM as source of truth: inventory all leads with generated candidate_url, live_url or urlNova, regardless of status (including unpublished proposals, lost and contacted leads). Reconcile distinct URLs, include desktop/mobile screenshots of actual website (not a proposal wrapper or missing media), and observed interaction evidence. Existing local checkouts are preliminary until linked to the exact CRM version; no generic registry or last-five-only sampling. Previous sites are negative references for the independent judge, never input templates for the visual generator. Compare each of three concepts against every recorded CRM website, and each candidate pair against each other, across hero composition, typography, palette, layout geometry, section sequence, navigation and motion language. Require substantive structural differences and concrete observations; recoloring, font swaps, or more animations do not count as new direction. If an actual reference cannot be accessed or observed, record the blocker and do not invent a PASS. Do not bypass preview access restrictions.

New Engine C review runs use schema v5. INDEPENDENT_DESIGN_DIRECTION requires a crmDesignHistory path/SHA-256 reference with a complete fresh active-CRM inventory (all lead rows, totalLeads, observedAt, complete=true, source=active_crm_read_only), hash-bound actual desktop/mobile PNGs plus interaction witness per distinct prior site URL, all A/B/C desktop mocks bound to prior candidate stage, mobile visuals, seven-dimension per-site and pairwise comparisons, independent reviewer ID, and explicit no-prior-baseline mode. The structural validator is not a visual judge and cannot prove truthfulness or inventory completeness independently; the reviewer must inspect actual CRM provenance, screenshots and motion evidence. Legacy runs remain readable but material redesigns start v5. Other engines follow the same authoring rule; their older deterministic gates are not automatically equivalent to v5. After the independent direction is selected, research both component catalogs and adapt only suitable patterns. Recheck implemented desktop/mobile visuals against the selected concept and CRM history before release. No publication implied.
