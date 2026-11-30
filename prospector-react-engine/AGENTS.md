<!-- BEGIN:nextjs-agent-rules -->

# This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->


### Component Research First (canonical, 2026-11-30)

Before implementing or materially redesigning ANY major section in any niche or engine, research BOTH 21st.dev and React Bits. Design direction and evidence safety remain authoritative: libraries supply interaction patterns, not site identity. Custom-first is superseded by research-first; use a custom implementation only after documenting why shortlisted patterns are unsuitable. Use public catalog research when MCP is unavailable; record actual attempts, query, source URL, results or observed unavailability, and a hash-bound evidence file. No paid retrieval without authorization. A provider outage is not a silent waiver; independently review the documented fallback. Do not copy code without confirmed commercial-use rights and attribution where required.

For every section category (hero, navigation, products_menu, gallery, services, testimonials, section_transitions, cta, other), record both provider searches, candidate names/URLs and assessments, adapt/custom decision and rationale; nonapplicable optional sections require a reason. Core hero, navigation, transitions and CTA cannot be skipped. The Engine C v4 review run requires a componentResearch path/SHA-256 reference to the v1 report at INDEPENDENT_DESIGN_DIRECTION, bound to the immutable source manifest, before implementation. Legacy v3 runs are not upgraded retroactively; start a new v4 run for material redesign. For new site review manifests set componentResearchPolicyVersion=1 and componentResearch={path,sha256} relative to review folder; active regeneration requires this evidence. Use the same research rules in all engines. Research evidence is structural, not proof of genuine browsing; independent review checks truthfulness, applicability, licenses, accessibility, mobile behavior, performance and reduced motion. Native code adaptation remains preferred over runtime dependency bloat. Existing previews are not retrospectively marked compliant.
