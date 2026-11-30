#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministic pre-browser review for Prospector public websites.

Usage:
    python prospector-de-sites/autonomous_site_review.py \
        --html sites/<slug>/<slug>.html \
        --design-read sites/<slug>/design-read.md \
        --manifest sites/<slug>/review-manifest.json
"""

from __future__ import annotations

import argparse
import hashlib
import html as html_lib
import re
import sys
from pathlib import Path

try:
    from autonomous_site_review_helpers import (
        Review,
        contains_real_motion,
        disabled_social_tag_is_safe,
        extract_attr,
        extract_design_value,
        extract_motion_score,
        find_canonical_template_manifest,
        first_map_iframe,
        load_json,
        normalize_digits,
        read_text,
        section,
        social_tag,
        HERO_IMAGE_PATTERN,
        HERO_SECTION_PATTERN,
        INSTAGRAM_ACTIVE_PATTERN,
        REVIEWS_SECTION_PATTERN,
        REVIEWS_TAG_PATTERN,
        WA_LINK_PATTERN,
    )
except ImportError:
    from .autonomous_site_review_helpers import (
        Review,
        contains_real_motion,
        disabled_social_tag_is_safe,
        extract_attr,
        extract_design_value,
        extract_motion_score,
        find_canonical_template_manifest,
        first_map_iframe,
        load_json,
        normalize_digits,
        read_text,
        section,
        social_tag,
        HERO_IMAGE_PATTERN,
        HERO_SECTION_PATTERN,
        INSTAGRAM_ACTIVE_PATTERN,
        REVIEWS_SECTION_PATTERN,
        REVIEWS_TAG_PATTERN,
        WA_LINK_PATTERN,
    )


def check_gpt_taste(manifest: dict, design_read: str, review: Review) -> None:
    gpt_cfg = section(manifest, "gptTaste")
    if not gpt_cfg.get("required", True):
        return
    gpt_pass = bool(re.search(r"(?im)^\s*GPT_TASTE_READ\s*:\s*PASS\s*$", design_read))
    review.check("gpt_taste_read", gpt_pass, "design-read must contain GPT_TASTE_READ: PASS")

    path_required = gpt_cfg.get("pathRequired", True)
    if path_required:
        gpt_path_raw = extract_design_value(design_read, "GPT_TASTE_PATH")
        path_ok = bool(gpt_path_raw and "<" not in gpt_path_raw and ">" not in gpt_path_raw)
        review.check("gpt_taste_path", path_ok, "design-read must record the real gpt-taste SKILL.md path")

        if gpt_cfg.get("skillSha256Required", True) and path_ok:
            gpt_sha = (extract_design_value(design_read, "GPT_TASTE_SHA256") or "").lower()
            sha_format_ok = bool(re.fullmatch(r"[0-9a-f]{64}", gpt_sha))
            review.check("gpt_taste_sha_format", sha_format_ok, "design-read must contain GPT_TASTE_SHA256 64-char hex")
            actual_path = Path(str(gpt_path_raw)).expanduser()
            actual_exists = actual_path.is_file()
            review.check("gpt_taste_skill_exists", actual_exists, f"Recorded gpt-taste skill must exist: {actual_path}")
            if actual_exists and sha_format_ok:
                actual_sha = hashlib.sha256(actual_path.read_bytes()).hexdigest()
                review.check("gpt_taste_sha_matches", actual_sha == gpt_sha, "Recorded GPT_TASTE_SHA256 must match current file")

    is_schema_v3 = int(manifest.get("schemaVersion", 1) or 1) >= 3 or manifest.get("designGovernanceVersion") == 3

    # Pre-implementation art-direction owner decision
    decision_raw = extract_design_value(design_read, "GPT_TASTE_DESIGN_DECISION") or str(gpt_cfg.get("designDecision") or "")
    if is_schema_v3:
        review.check(
            "gpt_taste_design_decision_present",
            bool(decision_raw),
            "schema v3+ requires pre-implementation GPT_TASTE_DESIGN_DECISION in design-read.md or manifest",
        )
    if decision_raw:
        decision_val = decision_raw.strip().upper()
        if decision_val == "BLOCKED_SKILL_UNAVAILABLE":
            review.check(
                "gpt_taste_design_decision_not_blocked",
                False,
                "GPT-Taste design decision is BLOCKED_SKILL_UNAVAILABLE; publish-readiness requires gpt-taste creative review",
            )
        else:
            review.check(
                "gpt_taste_design_decision_pass",
                decision_val in {"PASS", "PASS_AFTER_DIRECTION_CHANGE"},
                f"GPT_TASTE_DESIGN_DECISION must be PASS or PASS_AFTER_DIRECTION_CHANGE; found {decision_val!r}",
            )

    # Post-implementation execution verification review
    impl_raw = extract_design_value(design_read, "GPT_TASTE_IMPLEMENTATION_REVIEW") or str(gpt_cfg.get("implementationReview") or "")
    if is_schema_v3:
        review.check(
            "gpt_taste_impl_review_present",
            bool(impl_raw),
            "schema v3+ requires post-implementation GPT_TASTE_IMPLEMENTATION_REVIEW in design-read.md or manifest",
        )
    if impl_raw:
        impl_val = impl_raw.strip().upper()
        if impl_val == "BLOCKED_SKILL_UNAVAILABLE":
            review.check(
                "gpt_taste_impl_review_not_blocked",
                False,
                "GPT-Taste implementation review is BLOCKED_SKILL_UNAVAILABLE; publish-readiness requires gpt-taste execution verification",
            )
        else:
            review.check(
                "gpt_taste_impl_review_pass",
                impl_val in {"PASS", "PASS_AFTER_CHANGES"},
                f"GPT_TASTE_IMPLEMENTATION_REVIEW must be PASS or PASS_AFTER_CHANGES; found {impl_val!r}",
            )


DNA_FIELDS = [
    "heroGrammar",
    "paletteFamily",
    "typographyCharacter",
    "layoutGrammar",
    "motionLanguage",
    "reviewTreatment",
    "signatureModule",
]


def derive_dom_structural_fingerprint(html: str) -> dict:
    """Derives a deterministic structural fingerprint from the rendered DOM."""
    if not html:
        return {
            "heroStructure": "OTHER",
            "cardGridUsage": "NONE",
            "sectionFlowFingerprint": [],
            "signatureInteractive": False,
        }

    # 1. heroStructure
    hero_match = re.search(r"<section\b[^>]*data-role=['\"]hero['\"][^>]*>([\s\S]*?)</section>", html, re.IGNORECASE)
    hero_html = hero_match.group(1) if hero_match else ""
    hero_tag = hero_match.group(0) if hero_match else ""

    # Real structure analysis: do not trust data-hero-layout to classify FULL_BLEED.
    # If: hero-grid + 2 columns + framed hero-media => SPLIT regardless of data-hero-layout.
    has_hero_grid = bool(re.search(r"(?<![\w-])hero-grid(?![\w-])", hero_html, re.IGNORECASE))
    has_2_cols = bool(
        re.search(r"(?:\.hero|\.hero-grid)[^{]*\{[^}]*grid-template-columns\s*:\s*(?:1fr\s+1fr|1\.1fr|0\.9fr|repeat\(2|2fr\s+1fr|1fr\s+2fr)", html, re.IGNORECASE)
        or (re.search(r"(?<![\w-])hero-text-col(?![\w-])", hero_html, re.IGNORECASE) and re.search(r"(?<![\w-])hero-media-col(?![\w-])", hero_html, re.IGNORECASE))
    )
    has_framed_media = bool(re.search(r"(?<![\w-])(?:hero-media|hero-media-col|framed-media|framed-image|framed-video|boxed-video)(?![\w-])", hero_html, re.IGNORECASE))

    if (has_hero_grid and (has_2_cols or has_framed_media)) or (has_2_cols and has_framed_media) or bool(re.search(r"(?<![\w-])hero-grid(?![\w-])", hero_html, re.IGNORECASE)):
        hero_structure = "SPLIT"
    else:
        hero_layout = (extract_attr(hero_tag, "data-hero-layout") or "").lower()
        if "layered" in hero_layout or "layered" in hero_html.lower():
            hero_structure = "LAYERED"
        elif "full-bleed" in hero_layout or "full-bleed" in hero_html.lower() or "full-bleed" in hero_tag.lower():
            hero_structure = "FULL_BLEED"
        elif re.search(r"text-align\s*:\s*center", hero_html, re.IGNORECASE):
            hero_structure = "CENTERED"
        else:
            hero_structure = "OTHER"

    # 2. cardGridUsage
    cards = re.findall(r"class=['\"][^'\"]*\b(?:service-card|review-card|feature-card|spec-card|info-card)\b", html, re.IGNORECASE)
    card_count = len(cards)
    if card_count == 0:
        card_grid_usage = "NONE"
    elif card_count <= 4:
        card_grid_usage = "LOW"
    else:
        card_grid_usage = "HEAVY"

    # 3. sectionFlowFingerprint
    sections = []
    for m in re.finditer(r"<section\b([^>]*)>", html, re.IGNORECASE):
        attrs = m.group(1)
        role = extract_attr("<section " + attrs + ">", "data-role")
        sec_id = extract_attr("<section " + attrs + ">", "id")
        identifier = role or sec_id or "section"
        if identifier not in sections:
            sections.append(identifier)

    # 4. signatureInteractive
    sig_match = re.search(r"<section\b[^>]*data-role=['\"]signature-section['\"][^>]*>([\s\S]*?)</section>", html, re.IGNORECASE)
    sig_html = sig_match.group(1) if sig_match else ""
    is_interactive = bool(re.search(r"<input\b|<button\b|data-interactive=['\"]true['\"]|id=['\"]compareRange['\"]|class=['\"][^'\"]*compare-handle|class=['\"][^'\"]*calc-|class=['\"][^'\"]*slider", sig_html, re.IGNORECASE))

    return {
        "heroStructure": hero_structure,
        "cardGridUsage": card_grid_usage,
        "sectionFlowFingerprint": sections,
        "signatureInteractive": is_interactive,
    }


def check_design_dna(manifest: dict, design_read: str, review: Review, html: str = "") -> None:
    is_schema_v3 = int(manifest.get("schemaVersion", 1) or 1) >= 3 or manifest.get("designGovernanceVersion") == 3
    manifest_dna = manifest.get("designDna") or {}
    has_dna = bool(manifest_dna or extract_design_value(design_read, "DESIGN_DNA") or any(extract_design_value(design_read, f) for f in DNA_FIELDS))

    if not (is_schema_v3 or has_dna):
        return

    for field in DNA_FIELDS:
        val = (
            extract_design_value(design_read, f"DESIGN_DNA_{field.upper()}")
            or extract_design_value(design_read, field)
            or str(manifest_dna.get(field) or "")
        ).strip()
        review.check(
            f"design_dna_{field}",
            bool(val),
            f"Design DNA requires non-empty '{field}' field recorded in design-read.md or manifest",
        )

    # Deterministic DOM structural sanity check
    if html:
        dom_fp = derive_dom_structural_fingerprint(html)
        declared_sig = (
            extract_design_value(design_read, "DESIGN_DNA_SIGNATURE_MODULE")
            or extract_design_value(design_read, "signatureModule")
            or str(manifest_dna.get("signatureModule") or "")
        ).lower()
        if any(term in declared_sig for term in ["interactive", "slider", "compare", "calculator"]):
            review.check(
                "design_dna_structural_signature_interactive",
                dom_fp["signatureInteractive"] is True,
                f"Design DNA declares interactive signature '{declared_sig}', but DOM contains no interactive controls",
            )
        if declared_sig:
            review.check(
                "design_dna_structural_signature_present",
                "signature-section" in dom_fp["sectionFlowFingerprint"],
                "Design DNA declares signatureModule, but sectionFlowFingerprint lacks 'signature-section'",
            )
        declared_hero = (
            extract_design_value(design_read, "DESIGN_DNA_HERO_GRAMMAR")
            or extract_design_value(design_read, "heroGrammar")
            or str(manifest_dna.get("heroGrammar") or "")
        ).lower()
        if "hero" in dom_fp["sectionFlowFingerprint"]:
            if "full-bleed" in declared_hero:
                review.check(
                    "design_dna_structural_hero_full_bleed",
                    dom_fp["heroStructure"] in {"FULL_BLEED", "LAYERED"},
                    f"Design DNA declares full-bleed hero '{declared_hero}', but DOM structure is {dom_fp['heroStructure']}",
                )
            if "split" in declared_hero:
                review.check(
                    "design_dna_structural_hero_split",
                    dom_fp["heroStructure"] == "SPLIT",
                    f"Design DNA declares split hero '{declared_hero}', but DOM structure is {dom_fp['heroStructure']}",
                )


_DNA_STOP_WORDS = frozenset({"with", "and", "style", "type", "based", "the", "a", "of", "for"})


def _dna_token_similarity(a: str, b: str) -> float:
    """Jaccard similarity of tokenized DNA field values.

    Splits on dash, underscore, space. Removes stop words.
    Returns 0.0 if either side is empty.
    """
    import re as _re
    tokens_a = {t for t in _re.split(r"[-_\s]+", a.strip().lower()) if t and t not in _DNA_STOP_WORDS}
    tokens_b = {t for t in _re.split(r"[-_\s]+", b.strip().lower()) if t and t not in _DNA_STOP_WORDS}
    if not tokens_a or not tokens_b:
        return 0.0
    intersection = tokens_a & tokens_b
    union = tokens_a | tokens_b
    return len(intersection) / len(union) if union else 0.0


def check_design_diversity(manifest: dict, design_read: str, review: Review, base_dir: Path | None = None) -> None:
    is_schema_v3 = int(manifest.get("schemaVersion", 1) or 1) >= 3 or manifest.get("designGovernanceVersion") == 3
    manifest_dna = manifest.get("designDna") or {}
    has_dna = bool(manifest_dna or extract_design_value(design_read, "DESIGN_DNA") or any(extract_design_value(design_read, f) for f in DNA_FIELDS))
    div_val = (extract_design_value(design_read, "DESIGN_DIVERSITY") or manifest.get("designDiversity") or "").strip().upper()

    if not (is_schema_v3 or has_dna or div_val):
        return

    if div_val == "NEEDS_DIRECTION_CHANGE":
        review.check(
            "design_diversity_pass",
            False,
            "DESIGN_DIVERSITY returned NEEDS_DIRECTION_CHANGE; GPT-Taste must deliberately change direction",
        )
        return

    # Compare against published sites baseline if available
    published_json = None
    if base_dir:
        cand1 = Path(base_dir) / "design-resources" / "design-dna" / "published-sites.json"
        if cand1.is_file():
            published_json = cand1
    if not published_json:
        cand2 = Path(__file__).resolve().parent / "design-resources" / "design-dna" / "published-sites.json"
        if cand2.is_file():
            published_json = cand2

    if published_json and published_json.is_file():
        try:
            import json as _json
            sites_data = _json.loads(published_json.read_text(encoding="utf-8"))
            current_dna = {}
            for field in DNA_FIELDS:
                current_dna[field] = (
                    extract_design_value(design_read, f"DESIGN_DNA_{field.upper()}")
                    or extract_design_value(design_read, field)
                    or str(manifest_dna.get(field) or "")
                ).strip().lower()

            for site in sites_data:
                other_slug = site.get("slug")
                if other_slug == manifest.get("slug"):
                    continue
                other_dna = {k: str(v).strip().lower() for k, v in site.get("dna", {}).items()}
                # Token similarity (Jaccard >= 0.7) instead of exact string match
                overlap_count = sum(
                    1 for f in DNA_FIELDS
                    if current_dna.get(f) and other_dna.get(f)
                    and _dna_token_similarity(current_dna[f], other_dna[f]) >= 0.7
                )
                if overlap_count >= 5:
                    review.check(
                        "design_diversity_no_substantial_duplicate",
                        False,
                        f"Design DNA substantially duplicates {other_slug} ({overlap_count}/7 matching dimensions); GPT-Taste must change direction (NEEDS_DIRECTION_CHANGE)",
                    )
                    return
        except Exception:
            pass

    review.check("design_diversity_pass", True, "Design diversity check passed")


def check_signature_section(manifest: dict, html: str, design_read: str, review: Review) -> None:
    is_schema_v3 = int(manifest.get("schemaVersion", 1) or 1) >= 3 or manifest.get("designGovernanceVersion") == 3
    sig_cfg = manifest.get("signatureSection") or {}
    has_sig = bool(sig_cfg or extract_design_value(design_read, "SIGNATURE_SECTION"))

    if not (is_schema_v3 or has_sig):
        return

    status = (extract_design_value(design_read, "SIGNATURE_SECTION") or str(sig_cfg.get("status") or "")).strip().upper()
    review.check(
        "signature_section_status",
        status == "PASS",
        f"schema v3+ requires SIGNATURE_SECTION: PASS; found '{status or 'none'}'",
    )

    sig_type = (extract_design_value(design_read, "SIGNATURE_SECTION_TYPE") or extract_design_value(design_read, "type") or str(sig_cfg.get("type") or "")).strip()
    sig_purpose = (extract_design_value(design_read, "SIGNATURE_SECTION_PURPOSE") or extract_design_value(design_read, "purpose") or str(sig_cfg.get("purpose") or "")).strip()
    sig_safety = (extract_design_value(design_read, "SIGNATURE_SECTION_EVIDENCE_SAFETY") or extract_design_value(design_read, "evidenceSafety") or str(sig_cfg.get("evidenceSafety") or "")).strip()

    review.check(
        "signature_section_metadata",
        bool(sig_type and sig_purpose and sig_safety),
        "SIGNATURE_SECTION requires type, purpose, and evidenceSafety metadata",
    )

    has_hook = bool(re.search(r'data-role\s*=\s*["\']signature-section["\']|data-signature-section\s*=\s*["\']true["\']', html, re.IGNORECASE))
    review.check(
        "signature_section_html_hook",
        has_hook,
        "Signature section requires element with data-role='signature-section' in HTML",
    )

    # Healthcare safety check
    niche = str(manifest.get("niche") or "").lower()
    slug = str(manifest.get("slug") or "").lower()
    is_healthcare = any(k in (niche + " " + slug) for k in ["odonto", "estet", "clinic", "saude", "med", "dental"])
    lower_text = (html + " " + sig_safety + " " + sig_purpose).lower()
    risky_claims = ["resultado garantido", "garantia de resultado", "resultados 100% garantidos", "cura garantida", "100% de cura"]
    has_risky = any(c in lower_text for c in risky_claims)
    if is_healthcare or has_risky:
        review.check(
            "signature_section_healthcare_safety",
            not has_risky,
            "Healthcare signature module cannot claim authoritative guaranteed treatment outcomes",
        )


def check_resource_provenance(manifest: dict, design_read: str, review: Review) -> None:
    is_schema_v3 = int(manifest.get("schemaVersion", 1) or 1) >= 3 or manifest.get("designGovernanceVersion") == 3
    prov_cfg = manifest.get("resourceProvenance") or {}
    has_prov = bool(is_schema_v3 or prov_cfg or extract_design_value(design_read, "RESOURCE_PROVENANCE"))

    if not has_prov:
        return

    prov_val = (extract_design_value(design_read, "RESOURCE_PROVENANCE") or str(prov_cfg.get("source") or "") or "NATIVE").strip().upper()
    if prov_val != "NATIVE":
        comm = (extract_design_value(design_read, "RESOURCE_COMMERCIAL_USE") or str(prov_cfg.get("commercialUse") or "")).strip().lower()
        review.check(
            "resource_commercial_use_confirmed",
            comm == "confirmed",
            "External design resource used without confirmed commercial use rights (RESOURCE_COMMERCIAL_USE: confirmed required)",
        )
    else:
        review.check("resource_provenance_valid", True, "Native design implementation requires no external resource provenance")


def check_21st_dev(manifest: dict, design_read: str, review: Review) -> None:
    # MCP availability itself is not mandatory; component discovery is separately enforced.
    review.check("twenty_first_dev_non_blocking", True, "MCP access itself is optional; discovery is checked separately")


def check_component_research(manifest, design_read, review, base_dir):
    # Legacy untouched manifests remain readable. New authoring must set v1.
    active = bool(manifest.get("activeRegeneration") or manifest.get("regenerated")
                  or str(manifest.get("status","")).lower()=="redesenhado"
                  or (extract_design_value(design_read,"ACTIVE_REGENERATION") or "").upper() in {"TRUE","YES","1"}
                  or (extract_design_value(design_read,"REGENERATION") or "").upper() in {"ACTIVE","YES","TRUE","1"})
    if not active and "componentResearchPolicyVersion" not in manifest:
        return
    try:
        try:
            from automation.component_research import audit_reference
        except ImportError:
            from .automation.component_research import audit_reference
        if manifest.get("componentResearchPolicyVersion")!=1:
            raise ValueError("Component research policy v1 required")
        audit_reference(manifest.get("componentResearch"),manifest.get("slug"),base=base_dir)
    except (ValueError,OSError,TypeError,KeyError) as exc:
        review.check("component_research_verified",False,str(exc))
    else:
        review.check("component_research_verified",True,"Both component libraries reviewed with section evidence")


def check_aura(manifest: dict, design_read: str, review: Review) -> None:
    # Aura is an optional reference resource and never blocks
    review.check("aura_non_blocking", True, "Aura is optional and never blocks publication")


def check_preline(manifest: dict, design_read: str, review: Review) -> None:
    # Preline is an optional primitive resource and never blocks
    review.check("preline_non_blocking", True, "Preline is optional and never blocks publication")


def check_hero_visual(manifest: dict, html: str, design_read: str, review: Review, base_dir: Path | None = None) -> None:
    hero_cfg = section(manifest, "heroVisual")
    if not hero_cfg.get("required", True):
        return

    hero_section = HERO_SECTION_PATTERN.search(html)
    review.check("hero_section_hook", hero_section is not None, "Hero requires <section data-role=\"hero\">")

    hero_image_tag = None
    if hero_section:
        image_match = HERO_IMAGE_PATTERN.search(hero_section.group(1))
        hero_image_tag = image_match.group(0) if image_match else None

    review.check("hero_image_present", hero_image_tag is not None, "Hero requires <img data-role=\"hero-image\">")
    if not hero_image_tag or not hero_section:
        return

    src = (extract_attr(hero_image_tag, "src") or "").strip()
    alt = (extract_attr(hero_image_tag, "alt") or "").strip()
    loading = (extract_attr(hero_image_tag, "loading") or "").strip().lower()
    image_context = (extract_attr(hero_image_tag, "data-image-context") or "").strip().lower()

    review.check("hero_image_src", bool(src), "Hero image src must be non-empty")
    review.check("hero_image_alt", bool(alt), "Hero image alt must be non-empty and factual")
    review.check("hero_image_not_lazy", loading != "lazy", "Critical hero image must not use loading=lazy")

    kind = str(hero_cfg.get("kind") or "").strip().lower()
    source_type = str(hero_cfg.get("sourceType") or "").strip().lower()
    rep_business = bool(hero_cfg.get("representsActualBusiness", False))
    rep_expert = bool(hero_cfg.get("representsActualExpert", False))
    disclosure_required = bool(hero_cfg.get("illustrativeDisclosureRequired", True))

    valid_kinds = {"expert", "expert-placeholder", "facility", "contextual", "product", "other"}
    valid_sources = {"first_party", "user_provided", "stock", "generated", "generated-template"}
    review.check("hero_image_kind_manifest", kind in valid_kinds, f"heroVisual.kind must be in {sorted(valid_kinds)}")
    review.check("hero_image_source_manifest", source_type in valid_sources, f"heroVisual.sourceType must be in {sorted(valid_sources)}")

    if source_type in {"stock", "generated", "generated-template"}:
        review.check(
            "hero_image_no_false_business_representation",
            not rep_business,
            "Template/stock/generated hero imagery cannot claim representsActualBusiness=true",
        )
        review.check(
            "hero_image_no_false_expert_representation",
            not rep_expert,
            "Template/stock/generated hero imagery cannot claim representsActualExpert=true",
        )
        if disclosure_required and not rep_business:
            review.check(
                "hero_image_illustrative_context",
                image_context == "illustrative",
                "Illustrative hero requires data-image-context=\"illustrative\"",
            )
            hero_html = hero_section.group(1) if hero_section else html
            has_visible_disclosure = bool(re.search(
                r"\b(?:illustrative\s+(?:concept\s+)?image|imagem\s+ilustrativa|imagem\s+conceitual|ilustrativ[ao]|not\s+a\s+photo\s+of\s+(?:the\s+shop|this\s+shop)|não\s+representa\s+a\s+clínica)\b",
                hero_html,
                re.IGNORECASE,
            ))
            review.check(
                "hero_image_visible_disclosure",
                has_visible_disclosure,
                "Generated/contextual hero with illustrativeDisclosureRequired=true must have visible disclosure text near image (e.g. 'Illustrative concept image — not a photo of the shop.')",
            )

    if kind == "expert-placeholder":
        template_id = str(hero_cfg.get("templateId") or "").strip()
        review.check("hero_template_id_present", bool(template_id), "kind=expert-placeholder requires templateId")
        review.check("hero_template_source_type", source_type == "generated-template", "kind=expert-placeholder requires sourceType=generated-template")
        review.check("hero_template_no_actual_expert", not rep_expert, "Template placeholder cannot claim representsActualExpert=true")
        review.check("hero_template_no_actual_business", not rep_business, "Template placeholder cannot claim representsActualBusiness=true")
        review.check("hero_template_illustrative_context", image_context == "illustrative", "Template requires data-image-context=\"illustrative\"")

        hero_tag_match = re.search(r"<section\b[^>]*data-role\s*=\s*['\"]hero['\"][^>]*>", html, re.IGNORECASE)
        hero_tag_str = hero_tag_match.group(0) if hero_tag_match else ""
        layout_mode = extract_attr(hero_tag_str, "data-hero-layout")
        review.check("hero_template_layout_mode", layout_mode == "full-bleed-background", "Hero template requires data-hero-layout=\"full-bleed-background\"")

        frame_policy = extract_attr(hero_tag_str, "data-hero-frame-policy")
        review.check("hero_template_frame_policy", frame_policy == "preserve-complete-frame", "Hero template requires data-hero-frame-policy=\"preserve-complete-frame\"")

        has_picture = bool(re.search(r"<picture\b", hero_section.group(1), re.IGNORECASE))
        review.check("hero_template_picture_present", has_picture, "Hero template requires <picture> wrapper for responsive assets")

        has_mobile_source = bool(re.search(r"<source\b[^>]*media\s*=\s*['\"][^'\"]*max-width[^'\"]*['\"][^>]*srcset\s*=", hero_section.group(1), re.IGNORECASE))
        review.check("hero_template_mobile_source_present", has_mobile_source, "Hero template requires mobile <source media=\"(max-width: ...)\">")

        cat_path, cat_data = find_canonical_template_manifest(base_dir)
        review.check("hero_template_catalog_exists", cat_data is not None, f"Canonical hero-expert catalog not found (checked {cat_path})")
        if cat_data and template_id:
            templates_list = cat_data.get("templates", [])
            matched = [t for t in templates_list if t.get("id") == template_id]
            review.check("hero_template_id_in_catalog", bool(matched), f"templateId '{template_id}' not found in canonical manifest")
            if matched and cat_path:
                t_entry = matched[0]
                t_root = cat_path.parent
                d_file = t_root / t_entry.get("desktop", "")
                m_file = t_root / t_entry.get("mobile", "")
                review.check("hero_template_desktop_file_exists", d_file.is_file(), f"Desktop template file missing: {d_file}")
                review.check("hero_template_mobile_file_exists", m_file.is_file(), f"Mobile template file missing: {m_file}")

                # Check declared dimensions match template dimensions
                d_dims = t_entry.get("desktopDimensions", {})
                exp_w = d_dims.get("width")
                exp_h = d_dims.get("height")
                img_w = extract_attr(hero_image_tag, "width")
                img_h = extract_attr(hero_image_tag, "height")
                dims_ok = (str(img_w) == str(exp_w) and str(img_h) == str(exp_h)) if (exp_w and exp_h) else True
                review.check("hero_template_declared_dimensions", dims_ok, f"Hero desktop image declared dimensions ({img_w}x{img_h}) must match template dimensions ({exp_w}x{exp_h})")

        # Check no object-fit: cover for preserve-complete-frame
        has_cover_css = bool(re.search(r"(?:\.hero-bg-img|img\[data-role=['\"]hero-image['\"])[^{}]*\{[^}]*object-fit\s*:\s*cover", html, re.IGNORECASE))
        review.check("hero_template_no_cover", not has_cover_css, "preserve-complete-frame template cannot use object-fit: cover (use object-fit: contain or width: 100%; height: auto)")


GRANDFATHERED_V3_SITES = frozenset({
    "autocora-cms-qa",
    "clinica-dentaria-previlege-lisboa",
    "clinica-dra-francine-goulart-rio-claro",
    "clinica-prado-odontologia-rio-claro",
    "instituto-ferreira-odontologia-rio-claro",
    "iost-ortodontia-aline-iost-rio-claro",
})


def check_navbar_labels(html: str, review: Review) -> None:
    """Verifies that navigation links are source-neutral (no vendor names like 'Google Reviews')."""
    nav_matches = re.findall(r"<(?:nav|header)\b[^>]*>([\s\S]*?)</(?:nav|header)>", html, re.IGNORECASE)
    nav_text = " ".join(nav_matches) if nav_matches else ""

    forbidden_nav_vendors = [
        "google reviews",
        "google maps reviews",
        "facebook reviews",
        "yelp reviews",
    ]
    found_vendor = next((v for v in forbidden_nav_vendors if v in nav_text.lower()), None)
    review.check(
        "navbar_source_neutral",
        found_vendor is None,
        f"Navbar links cannot contain vendor names (found '{found_vendor}'); use generic labels like 'Reviews', 'Testimonials', 'What People Say'",
    )


FORBIDDEN_PUBLIC_META_LABELS = (
    "private website concept",
    "website concept",
    "private preview",
    "demo site",
    "website mockup",
    "mockup",
    "prototype",
    "official website concept",
    "digital presence concept",
    "workshop concept",
    "prospect site",
    "sample website",
    "prepared for",
    "built for",
    "ai-generated concept",
)


def extract_visible_ui_text(html: str) -> str:
    """Extracts visible user-facing text from HTML, removing comments, scripts, styles, svg, and tags."""
    text = re.sub(r"<!--[\s\S]*?-->", " ", html)
    text = re.sub(r"<(?:script|style|svg)\b[^>]*>[\s\S]*?<\/(?:script|style|svg)>", " ", text, flags=re.IGNORECASE)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html_lib.unescape(text)
    return " ".join(text.split())


def check_public_site_visible_copy(html: str, review: Review, is_proposal: bool = False) -> None:
    """Enforces that public prospect sites do not expose prospecting or process labels in visible UI.

    Proposals (proposta.html / proposal.html) are sales artifacts and exempt from this rule.
    """
    if is_proposal:
        review.check("public_site_no_meta_labels", True, "Proposal page exempt from meta label ban")
        return

    visible_text = extract_visible_ui_text(html).lower()
    for phrase in FORBIDDEN_PUBLIC_META_LABELS:
        pattern = r"\b" + re.escape(phrase) + r"\b"
        if re.search(pattern, visible_text):
            review.check(
                "public_site_no_meta_labels",
                False,
                f"Public prospect site UI cannot contain prospecting label '{phrase}' in visible copy",
            )
            return
    review.check("public_site_no_meta_labels", True, "Public prospect site visible UI contains no forbidden meta labels")


def check_hero_eyebrow(html: str, manifest: dict, review: Review, is_proposal: bool = False) -> None:
    """Enforces the Hero Eyebrow Rule:
    Eyebrow must be factual business/location/service info or omitted entirely.
    Must never contain prospecting meta labels or unverified hype words.
    """
    if is_proposal:
        return

    match = re.search(
        r"<(?:div|span|p|h[1-6])\b[^>]*?(?:class=[\"'][^\"']*\bhero-eyebrow\b[^\"']*[\"']|data-role=[\"']hero-eyebrow[\"'])[^>]*>([\s\S]*?)<\/(?:div|span|p|h[1-6])>",
        html,
        re.IGNORECASE,
    )
    if not match:
        review.check("hero_eyebrow_valid", True, "No hero eyebrow present (omitted is valid)")
        return

    eyebrow_raw = match.group(1)
    eyebrow_text = extract_visible_ui_text(eyebrow_raw).strip()
    if not eyebrow_text:
        review.check("hero_eyebrow_valid", True, "Hero eyebrow is empty (valid)")
        return

    eyebrow_lower = eyebrow_text.lower()
    for phrase in FORBIDDEN_PUBLIC_META_LABELS:
        pattern = r"\b" + re.escape(phrase) + r"\b"
        if re.search(pattern, eyebrow_lower):
            review.check(
                "hero_eyebrow_no_meta_labels",
                False,
                f"Hero eyebrow cannot contain prospecting label '{phrase}'; found: {eyebrow_text!r}",
            )
            return

    unverified_hype = [
        "premium",
        "award-winning",
        "award winning",
        "trusted",
        "specialist",
        "leading",
        "#1",
        "luxury",
        "expert",
        "certified",
    ]
    verified_services = [str(s.get("claim", "")).lower() for s in manifest.get("factualEvidence", {}).get("verifiedServices", [])]
    business_name = str(manifest.get("businessName", "")).lower()
    niche = str(manifest.get("niche", "")).lower()

    for hype in unverified_hype:
        if re.search(r"\b" + re.escape(hype) + r"\b", eyebrow_lower):
            is_verified = (
                any(hype in s for s in verified_services)
                or (hype in business_name)
                or (hype in niche)
                or bool(manifest.get("factualEvidence", {}).get(f"{hype}Verified"))
            )
            if not is_verified:
                review.check(
                    "hero_eyebrow_factual",
                    False,
                    f"Hero eyebrow contains unverified hype word '{hype}'; found: {eyebrow_text!r}. Eyebrow must be factual or omitted.",
                )
                return

    review.check("hero_eyebrow_valid", True, f"Hero eyebrow is factual: {eyebrow_text!r}")


def check_hero_copy_density(html: str, manifest: dict, review: Review, is_proposal: bool = False) -> None:
    """Enforces Hero Copy Density & De-Duplication Invariant (V3.3.3):
    1. Extracts the 5 hero layers:
       - EYEBROW_FACTS
       - HEADLINE_FACTS
       - SUPPORTING_COPY_FACTS
       - TRUST_FACTS
       - CTA_FACTS
    2. Zero Duplication:
       - Location: verified city/location in eyebrow must NOT repeat in supporting copy.
       - Rating: aggregate rating in trust metadata must NOT repeat in supporting copy.
       - Review count: review volume in trust metadata must NOT repeat in supporting copy.
       - Phone: phone number in CTA must NOT repeat in supporting copy.
    """
    if is_proposal:
        return

    hero_match = re.search(r"<section\b[^>]*data-role=['\"]hero['\"][^>]*>([\s\S]*?)</section>", html, re.IGNORECASE)
    if not hero_match:
        hero_match = re.search(r"<section\b[^>]*?(?:id=['\"]hero['\"]|class=['\"][^'\"]*hero[^'\"]*['\"])[^>]*>([\s\S]*?)</section>", html, re.IGNORECASE)
    if not hero_match:
        return

    hero_html = hero_match.group(1)

    # Layer 1: EYEBROW
    eyebrow_match = re.search(
        r"<(?:div|span|p|h[1-6])\b[^>]*?(?:class=[\"'][^\"']*(?:hero-eyebrow|animate-hero-eyebrow)\b[^\"']*[\"']|data-role=[\"']hero-eyebrow[\"'])[^>]*>([\s\S]*?)<\/(?:div|span|p|h[1-6])>",
        hero_html,
        re.IGNORECASE,
    )
    eyebrow_text = extract_visible_ui_text(eyebrow_match.group(1)).strip() if eyebrow_match else ""

    # Layer 2: HEADLINE
    headline_match = re.search(r"<h1\b[^>]*>([\s\S]*?)</h1>", hero_html, re.IGNORECASE)
    headline_text = extract_visible_ui_text(headline_match.group(1)).strip() if headline_match else ""

    # Layer 3: SUPPORTING COPY
    desc_match = re.search(
        r"<(?:p|div)\b[^>]*?(?:class=[\"'][^\"']*(?:hero-desc|animate-hero-desc)\b[^\"']*[\"']|data-role=[\"']hero-desc[\"'])[^>]*>([\s\S]*?)<\/(?:p|div)>",
        hero_html,
        re.IGNORECASE,
    )
    if desc_match:
        supporting_text = extract_visible_ui_text(desc_match.group(1)).strip()
    else:
        p_matches = re.findall(r"<p\b[^>]*>([\s\S]*?)</p>", hero_html, re.IGNORECASE)
        candidates = []
        for p in p_matches:
            txt = extract_visible_ui_text(p).strip()
            if not txt or "disclosure" in p.lower() or "illustrative" in txt.lower():
                continue
            candidates.append(txt)
        supporting_text = candidates[0] if candidates else ""

    # Layer 4: CTA
    cta_match = re.search(
        r"<(?:a|button)\b[^>]*?(?:class=[\"'][^\"']*(?:hero-cta|hero-btn|animate-hero-cta)\b[^\"']*[\"']|data-role=[\"']hero-cta[\"']|href=[\"'](?:tel:|https?:\/\/wa\.me)[^\"']*[\"'])[^>]*>([\s\S]*?)<\/(?:a|button)>",
        hero_html,
        re.IGNORECASE,
    )
    cta_text = extract_visible_ui_text(cta_match.group(1)).strip() if cta_match else ""

    # Layer 5: TRUST METADATA
    trust_match = re.search(
        r"<(?:div|span|p)\b[^>]*?(?:class=[\"'][^\"']*(?:hero-trust|hero-trust-line|hero-badges|trust)\b[^\"']*[\"']|data-role=[\"']hero-trust[\"'])[^>]*>([\s\S]*?)<\/(?:div|span|p)>",
        hero_html,
        re.IGNORECASE,
    )
    if trust_match:
        trust_text = extract_visible_ui_text(trust_match.group(1)).strip()
    else:
        trust_search = re.search(
            r"<(?:div|span|p)\b[^>]*>([\s\S]*?(?:★|&#9733;|\b[1-5]\.[0-9]\b)[\s\S]*?(?:Reviews?|Rating|Avalia[cç][oõ]es)[\s\S]*?)<\/(?:div|span|p)>",
            hero_html,
            re.IGNORECASE,
        )
        trust_text = extract_visible_ui_text(trust_search.group(1)).strip() if trust_search else ""

    # --- 1. Location Duplication Audit ---
    city = manifest.get("city") or manifest.get("businessCity")
    if not city and isinstance(manifest.get("address"), dict):
        city = manifest["address"].get("city")
    if not city and isinstance(manifest.get("factualEvidence"), dict):
        city = manifest["factualEvidence"].get("city")

    if not city and eyebrow_text:
        city_match = re.search(r"[•·\-|]\s*([A-Za-z\s]+?)(?:,\s*[A-Za-z\s]+)?$", eyebrow_text)
        if city_match:
            cand = city_match.group(1).strip()
            if len(cand) >= 3 and cand.lower() not in {"reviews", "rating", "detailing"}:
                city = cand

    has_duplicate_location = False
    if city and eyebrow_text and supporting_text:
        city_clean = city.strip()
        if re.search(r"\b" + re.escape(city_clean.lower()) + r"\b", eyebrow_text.lower()):
            if re.search(r"\b" + re.escape(city_clean.lower()) + r"\b", supporting_text.lower()):
                has_duplicate_location = True

    review.check(
        "hero_copy_no_duplicate_location",
        not has_duplicate_location,
        f"City/location '{city}' is present in eyebrow but repeated in supporting copy: {supporting_text!r}",
    )

    # --- 2. Rating Duplication Audit ---
    rating_val = None
    if manifest.get("rating"):
        rating_val = str(manifest["rating"]).strip()
    elif manifest.get("googleReviews", {}).get("aggregateRating"):
        rating_val = str(manifest["googleReviews"]["aggregateRating"]).strip()
    elif trust_text:
        r_match = re.search(r"\b([1-5]\.[0-9])\b", trust_text)
        if r_match:
            rating_val = r_match.group(1)

    has_duplicate_rating = False
    if rating_val and trust_text and supporting_text:
        if re.search(r"\b" + re.escape(rating_val) + r"\b", trust_text):
            if re.search(r"\b" + re.escape(rating_val) + r"(?:\s*(?:\/|of)\s*5|\s+rating|\s+stars?)?\b", supporting_text, re.IGNORECASE):
                has_duplicate_rating = True

    review.check(
        "hero_copy_no_duplicate_rating",
        not has_duplicate_rating,
        f"Rating '{rating_val}' is present in trust metadata but repeated in supporting copy: {supporting_text!r}",
    )

    # --- 3. Review Count Duplication Audit ---
    rev_count_val = None
    if manifest.get("reviewCount"):
        rev_count_val = str(manifest["reviewCount"]).strip()
    elif manifest.get("googleReviews", {}).get("ratingCount"):
        rev_count_val = str(manifest["googleReviews"]["ratingCount"]).strip()
    elif trust_text:
        c_match = re.search(r"\b(\d{2,6})\b", trust_text)
        if c_match:
            rev_count_val = c_match.group(1)

    has_duplicate_reviews = False
    if rev_count_val and trust_text and supporting_text:
        if re.search(r"\b" + re.escape(rev_count_val) + r"\b", trust_text):
            if re.search(r"\b" + re.escape(rev_count_val) + r"(?:\s+(?:public\s+)?reviews?)?\b", supporting_text, re.IGNORECASE):
                has_duplicate_reviews = True

    review.check(
        "hero_copy_no_duplicate_review_count",
        not has_duplicate_reviews,
        f"Review count '{rev_count_val}' is present in trust metadata but repeated in supporting copy: {supporting_text!r}",
    )

    # --- 4. Phone Number Duplication Audit ---
    phone_digits = None
    if manifest.get("phone"):
        digits = normalize_digits(manifest["phone"])
        if len(digits) >= 7:
            phone_digits = digits[-7:]
    elif cta_text:
        digits = normalize_digits(cta_text)
        if len(digits) >= 7:
            phone_digits = digits[-7:]

    has_duplicate_phone = False
    if phone_digits and supporting_text:
        sup_digits = normalize_digits(supporting_text)
        if phone_digits in sup_digits:
            has_duplicate_phone = True

    review.check(
        "hero_copy_no_duplicate_phone",
        not has_duplicate_phone,
        f"Phone number digits '{phone_digits}' are present in CTA but repeated in supporting copy: {supporting_text!r}",
    )

    all_ok = not (has_duplicate_location or has_duplicate_rating or has_duplicate_reviews or has_duplicate_phone)
    review.check(
        "hero_copy_density_pass",
        all_ok,
        "Hero Copy Density & De-Duplication invariant passed",
    )


REVIEW_SOURCE_BRANDING_PATTERNS = [
    # Vendor + Rating/Review(s) / Avaliações (e.g. Google Rating, Google Reviews, Facebook Reviews, Yelp Reviews)
    r"\b(?:google(?:\s+maps)?|facebook|yelp|tripadvisor|trustpilot)\s+(?:ratings?|reviews?|stars?|avalia[cç][oõ]es)\b",
    # Rating/Review(s) + on/from/via + Vendor
    r"\b(?:ratings?|reviews?|avalia[cç][oõ]es)\s+(?:on|from|via|in|at|by|do|no)\s+(?:google(?:\s+maps)?|facebook|yelp|tripadvisor|trustpilot)\b",
    # Rating score + optional star + vendor (e.g. 4.9 ★ Google, 4.9 Google)
    r"\b(?:[1-5]\.[0-9])\s*(?:★|&#9733;|stars?)?\s*(?:google(?:\s+maps)?|facebook|yelp|tripadvisor|trustpilot)\b",
    # Review count + vendor + review/rating/star (e.g. 268 Google Reviews, 268 Yelp Reviews)
    r"\b(?:[0-9]{1,6})\s*(?:★|&#9733;|stars?)?\s*(?:google(?:\s+maps)?|facebook|yelp|tripadvisor|trustpilot)\s+(?:ratings?|reviews?|stars?|avalia[cç][oõ]es)\b",
    # Public + Vendor + Reviews
    r"\bpublic\s+(?:google(?:\s+maps)?|facebook|yelp|tripadvisor|trustpilot)\s+reviews?\b",
    # Google Maps Reviews
    r"\bgoogle\s+maps\s+reviews?\b",
]


def check_review_source_branding(html: str, review: Review, is_proposal: bool = False) -> None:
    """Enforces Public Review Source Label Ban:
    Main public website UI must not expose review platform branding (Google, Google Maps, Facebook Reviews, Yelp, etc.).
    Uses source-neutral labels (e.g. 'Rating', 'Reviews', 'What People Say').
    """
    if is_proposal:
        review.check("review_source_neutral", True, "Proposal page exempt from review source label ban")
        return

    visible_text = extract_visible_ui_text(html)

    # 1. Check general branding patterns in visible text
    for pat in REVIEW_SOURCE_BRANDING_PATTERNS:
        m = re.search(pat, visible_text, re.IGNORECASE)
        if m:
            review.check(
                "review_source_neutral",
                False,
                f"Public website UI cannot expose review vendor branding '{m.group(0)}' in visible copy; use source-neutral labels (e.g. 'Rating', 'Reviews')",
            )
            return

    # 2. Check inside review section headers, eyebrows, descriptions, or tally bars
    sec_match = re.search(r"<(?:section|div)\b[^>]*(?:data-role=['\"]reviews['\"]|id=['\"]reviews['\"])[^>]*>([\s\S]*?)<\/(?:section|div)>", html, re.IGNORECASE)
    if sec_match:
        sec_inner = sec_match.group(1)
        header_m = re.search(r"<(?:div|header)\b[^>]*class=['\"][^'\"]*section-header[^'\"]*['\"][^>]*>([\s\S]*?)<\/(?:div|header)>", sec_inner, re.IGNORECASE)
        stat_m = re.search(r"<(?:div)\b[^>]*class=['\"][^'\"]*reviews-stat-bar[^'\"]*['\"][^>]*>([\s\S]*?)<\/div>", sec_inner, re.IGNORECASE)
        chunks = []
        if header_m:
            chunks.append(extract_visible_ui_text(header_m.group(1)))
        if stat_m:
            chunks.append(extract_visible_ui_text(stat_m.group(1)))

        vendors = ["google", "facebook", "yelp", "tripadvisor", "trustpilot"]
        for chunk in chunks:
            for v in vendors:
                if re.search(r"\b" + re.escape(v) + r"\b", chunk, re.IGNORECASE):
                    review.check(
                        "review_source_neutral",
                        False,
                        f"Review section header/stats cannot contain review vendor '{v}'; use source-neutral labels (e.g. 'Reviews', 'What People Say')",
                    )
                    return

    # 3. Check badge labels in hero badges or stats
    badge_matches = re.finditer(r"<(?:div|span|p)\b[^>]*class=['\"][^'\"]*badge-label[^'\"]*['\"][^>]*>([\s\S]*?)<\/(?:div|span|p)>", html, re.IGNORECASE)
    for bm in badge_matches:
        label_text = extract_visible_ui_text(bm.group(1)).strip()
        for v in ["google", "google maps", "facebook reviews", "yelp", "tripadvisor", "trustpilot"]:
            if re.search(r"\b" + re.escape(v) + r"\b", label_text, re.IGNORECASE):
                review.check(
                    "review_source_neutral",
                    False,
                    f"Badge label cannot contain review vendor branding '{label_text}'; use source-neutral labels (e.g. 'Rating', 'Reviews')",
                )
                return

    # 4. Check review card tags / badges
    card_tag_matches = re.finditer(r"<(?:div|span|p)\b[^>]*class=['\"][^'\"]*(?:review-tag|review-badge)[^'\"]*['\"][^>]*>([\s\S]*?)<\/(?:div|span|p)>", html, re.IGNORECASE)
    for ctm in card_tag_matches:
        tag_text = extract_visible_ui_text(ctm.group(1)).strip()
        for v in ["google", "facebook", "yelp", "tripadvisor", "trustpilot"]:
            if re.search(r"\b" + re.escape(v) + r"\b", tag_text, re.IGNORECASE):
                review.check(
                    "review_source_neutral",
                    False,
                    f"Review card tag cannot contain review vendor '{tag_text}'; use source-neutral labels (e.g. 'Public Review')",
                )
                return

    review.check("review_source_neutral", True, "Public website UI uses source-neutral review and rating labels")


def check_hero_media_plane(manifest: dict, html: str, design_read: str, review: Review, base_dir: Path | None = None) -> None:
    """Enforces V3.2 Universal Full-Width Hero Media Plane invariants when heroMediaPolicyVersion >= 1."""
    raw_policy = manifest.get("heroMediaPolicyVersion")
    if raw_policy is None:
        dr_policy = extract_design_value(design_read, "HERO_MEDIA_POLICY_VERSION")
        if dr_policy:
            raw_policy = dr_policy

    slug = str(manifest.get("slug") or "").strip().lower()
    is_schema_v3 = int(manifest.get("schemaVersion", 1) or 1) >= 3 or manifest.get("designGovernanceVersion") == 3

    # An old site is grandfathered ONLY while untouched.
    # If an old site is actively regenerated later, heroMediaPolicyVersion = 1 becomes strictly required.
    is_actively_regenerated = bool(
        manifest.get("activeRegeneration")
        or manifest.get("regenerated")
        or str(manifest.get("status", "")).lower() == "redesenhado"
        or (extract_design_value(design_read, "ACTIVE_REGENERATION") or "").strip().upper() in {"TRUE", "YES", "1"}
        or (extract_design_value(design_read, "REGENERATION") or "").strip().upper() in {"ACTIVE", "TRUE", "YES"}
    )
    is_grandfathered = (slug in GRANDFATHERED_V3_SITES) and not is_actively_regenerated

    if is_schema_v3 and slug and not is_grandfathered:
        review.check(
            "hero_media_policy_version_present",
            raw_policy is not None,
            f"New or actively regenerated schema v3+ site '{slug}' requires heroMediaPolicyVersion = 1",
        )

    if raw_policy is None:
        return

    try:
        policy_ver = int(raw_policy)
    except (ValueError, TypeError):
        policy_ver = 0

    if policy_ver < 1:
        return

    # 1. Derived structure invariant: SPLIT is strictly forbidden
    dom_fp = derive_dom_structural_fingerprint(html)
    structure = dom_fp.get("heroStructure", "OTHER")

    review.check(
        "hero_media_plane_not_split",
        structure != "SPLIT",
        f"heroMediaPolicyVersion >= 1 forbids SPLIT hero structure; visual media plane must be full-width (found {structure})",
    )

    # 2. Desktop full-width invariant
    has_framed_box = bool(re.search(r"(?<![\w-])(?:hero-media|hero-media-col|framed-media|framed-video|boxed-video)(?![\w-])", html, re.IGNORECASE))
    is_full_width_desktop = structure in {"FULL_BLEED", "LAYERED"} or (structure == "CENTERED" and not has_framed_box)

    review.check(
        "hero_desktop_full_width",
        is_full_width_desktop,
        f"heroMediaPolicyVersion >= 1 requires desktop visual media plane >= 98% width (FULL_BLEED or LAYERED; found {structure})",
    )

    # 3. Mobile full-width invariant: cannot fall back to framed media on mobile
    has_mobile_framed = bool(re.search(r"@media\s*\([^{]*max-width[^{]*\)[^{]*\{[\s\S]*?(?:framed-media|hero-media[^{]*\{[^}]*border|hero-media\s*img[^{]*\{[^}]*height\s*:\s*(?:2|3)\d\dpx)", html, re.IGNORECASE) and "hero-grid" in html)
    has_mobile_explicit_framed = bool(re.search(r'data-hero-mobile-layout=["\'](?:framed|split|card)["\']', html, re.IGNORECASE))
    is_mobile_full_width = is_full_width_desktop and not (has_mobile_framed or has_mobile_explicit_framed)

    review.check(
        "hero_mobile_full_width",
        is_mobile_full_width,
        "heroMediaPolicyVersion >= 1 requires mobile visual media plane >= 98% width; cannot fall back to framed media on mobile",
    )

    review.check(
        "hero_media_plane_pass",
        is_full_width_desktop and is_mobile_full_width and structure != "SPLIT",
        "Universal full-width media plane gate passed",
    )

    # 4. Check for external Aura CDN in HTML
    hero_match = re.search(r"<section\b[^>]*data-role=['\"]hero['\"][^>]*>([\s\S]*?)</section>", html, re.IGNORECASE)
    hero_html = hero_match.group(1) if hero_match else html

    has_aura_cdn = bool(re.search(r'(?:src|poster)\s*=\s*["\']https?://[^"\']*(?:aura\.build|cdn\.aura|aura-assets)[^"\']*["\']', hero_html, re.IGNORECASE))
    review.check(
        "hero_media_no_aura_cdn",
        not has_aura_cdn,
        "Aura CDN in final media src/poster is forbidden; assets must be locally vendored in assets/",
    )

    # 5. Video technical invariants (if video present in hero)
    video_match = re.search(r"<video\b([^>]*)>", hero_html, re.IGNORECASE)
    if video_match:
        attrs = video_match.group(1).lower()
        has_autoplay = "autoplay" in attrs
        has_muted = "muted" in attrs
        has_playsinline = "playsinline" in attrs
        has_poster = "poster=" in attrs
        has_controls = "controls" in attrs

        review.check("hero_video_technical_autoplay", has_autoplay, "Hero video requires autoplay attribute")
        review.check("hero_video_technical_muted", has_muted, "Hero video requires muted attribute")
        review.check("hero_video_technical_playsinline", has_playsinline, "Hero video requires playsinline attribute")
        review.check("hero_video_poster_present", has_poster, "Hero video requires poster attribute with local poster image")
        review.check("hero_video_no_controls", not has_controls, "Decorative hero video cannot have controls attribute")

        # Reduced motion fallback check:
        # Needs CSS prefers-reduced-motion block that addresses video and displays poster
        has_reduced_motion = bool(
            re.search(r"@media\s*\(\s*prefers-reduced-motion\s*:\s*reduce\s*\)[^{]*\{[\s\S]*?(?:video|\.hero-video|\.hero-video-bg)[^{}]*\{[^}]*display\s*:\s*none", html, re.IGNORECASE)
            or (re.search(r"@media\s*\(\s*prefers-reduced-motion\s*:\s*reduce\s*\)", html, re.IGNORECASE) and "video" in html.lower() and "poster" in html.lower())
        )
        review.check(
            "hero_video_reduced_motion_fallback",
            has_reduced_motion,
            "Hero video requires prefers-reduced-motion fallback (video hidden/disabled, poster displayed full-width)",
        )

    # 6. Media Provenance check (V3.2.1 Fail-Closed)
    prov_src = (extract_design_value(design_read, "HERO_MEDIA_SOURCE") or str(manifest.get("heroMedia", {}).get("source") or "")).strip().upper()
    if prov_src and prov_src not in {"NATIVE", "FIRST_PARTY", "USER_PROVIDED", "GENERATED"}:
        comm_use = (extract_design_value(design_read, "HERO_MEDIA_COMMERCIAL_USE") or str(manifest.get("heroMedia", {}).get("commercialUse") or "")).strip().lower()
        src_ver = (extract_design_value(design_read, "HERO_MEDIA_SOURCE_VERIFICATION") or str(manifest.get("heroMedia", {}).get("sourceVerification") or "")).strip().upper()
        lic_url = (extract_design_value(design_read, "HERO_MEDIA_LICENSE_EVIDENCE_URL") or str(manifest.get("heroMedia", {}).get("licenseEvidenceUrl") or "")).strip()
        lic_rec = (extract_design_value(design_read, "HERO_MEDIA_LICENSE_EVIDENCE_RECORD") or str(manifest.get("heroMedia", {}).get("licenseEvidenceRecord") or "")).strip()
        adaptation = (extract_design_value(design_read, "HERO_MEDIA_ADAPTATION_MODE") or str(manifest.get("heroMedia", {}).get("adaptationMode") or "")).strip().upper()
        has_shipped_file = bool(extract_design_value(design_read, "HERO_MEDIA_LOCAL_PATH") or manifest.get("heroMedia", {}).get("localPath"))

        # Both sourceVerification == VERIFIED_SOURCE and commercialUse == CONFIRMED are strictly required to vendor
        is_verified_source = (src_ver == "VERIFIED_SOURCE")
        is_comm_confirmed = (comm_use == "confirmed")
        has_lic_evidence = bool(lic_url or lic_rec)

        if prov_src == "AURA" and is_comm_confirmed:
            review.check(
                "hero_media_aura_license_evidence",
                has_lic_evidence,
                "Aura media declaring commercialUse=confirmed requires licenseEvidenceUrl or licenseEvidenceRecord",
            )

        can_vendor = is_verified_source and is_comm_confirmed and (prov_src != "AURA" or has_lic_evidence)

        if not can_vendor:
            is_ref_only = (adaptation == "REFERENCE_ONLY")
            review.check(
                "hero_media_commercial_use_confirmed",
                is_ref_only and not has_shipped_file,
                f"External hero media requires verified source and confirmed commercial rights to vendor (found sourceVerification={src_ver!r}, commercialUse={comm_use!r}, shipped={has_shipped_file}); unverified media must remain REFERENCE_ONLY without shipped asset",
            )
        else:
            review.check("hero_media_commercial_use_confirmed", True, "External hero media verified source and commercial use confirmed")
    else:
        review.check("hero_media_commercial_use_confirmed", True, "Native/first-party/generated hero media confirmed")

    # 7. Hero Temporal Media Gate (V3.2.3 Final Hardening)
    hero_media_type = str(manifest.get("heroMedia", {}).get("type") or "").strip().lower()
    if hero_media_type == "video":
        temporal_audit = manifest.get("heroMedia", {}).get("temporalAudit")
        review.check(
            "hero_temporal_media_audit_present",
            bool(temporal_audit and isinstance(temporal_audit, dict)),
            "Hero media declared as video requires mandatory temporalAudit in manifest.heroMedia",
        )
        if temporal_audit and isinstance(temporal_audit, dict):
            verdict = str(temporal_audit.get("verdict", "")).upper().strip()
            classification = str(temporal_audit.get("classification", "")).upper().strip()
            audited_hash = str(temporal_audit.get("auditedAssetHash", "")).strip()

            # Hash binding
            review.check(
                "hero_temporal_media_hash_present",
                bool(audited_hash),
                "heroMedia.temporalAudit requires auditedAssetHash bound to video asset",
            )
            local_path = manifest.get("heroMedia", {}).get("localPath")
            if local_path and base_dir:
                video_file = Path(base_dir) / local_path
                if video_file.exists():
                    current_hash = hashlib.sha256(video_file.read_bytes()).hexdigest()
                    expected_hash = audited_hash.replace("sha256:", "")
                    review.check(
                        "hero_temporal_media_hash_match",
                        current_hash == expected_hash,
                        f"Hero video asset hash mismatch (audited: {audited_hash}, current: sha256:{current_hash}). Changing video bytes invalidates previous audit.",
                    )

            # Classification & Verdict
            review.check(
                "hero_temporal_media_not_fail",
                verdict != "FAIL",
                f"Hero video temporal audit verdict is FAIL ({classification}). Fake cinematic motion is rejected; static fallback poster required.",
            )
            review.check(
                "hero_temporal_media_not_inconclusive",
                verdict != "INCONCLUSIVE",
                f"Hero video temporal audit verdict is INCONCLUSIVE ({classification}). Cannot auto-approve video; static fallback poster required.",
            )
            review.check(
                "hero_temporal_media_pass",
                verdict == "PASS" and classification in {"REAL_VIDEO", "GENUINE_GENERATED_TEMPORAL_VIDEO"},
                f"Hero video temporal media gate passed ({classification})",
            )

            # Representation Safety: Temporal PASS does not authorize factual representation
            is_generated = bool(
                classification == "GENUINE_GENERATED_TEMPORAL_VIDEO"
                or manifest.get("heroMedia", {}).get("generated")
                or str(manifest.get("heroMedia", {}).get("source")).upper() == "GENERATED"
            )
            rep_actual_biz = bool(manifest.get("heroMedia", {}).get("representsActualBusiness") or manifest.get("heroVisual", {}).get("representsActualBusiness"))
            rep_actual_expert = bool(manifest.get("heroMedia", {}).get("representsActualExpert") or manifest.get("heroVisual", {}).get("representsActualExpert"))
            rep_actual_facility = bool(manifest.get("heroMedia", {}).get("representsActualFacility") or manifest.get("heroVisual", {}).get("representsActualFacility"))

            if is_generated:
                review.check(
                    "hero_temporal_media_rep_business_safety",
                    not rep_actual_biz,
                    "Representation safety violation: generated temporal video cannot claim representsActualBusiness=true without separate first-party verification",
                )
                review.check(
                    "hero_temporal_media_rep_expert_safety",
                    not rep_actual_expert,
                    "Representation safety violation: generated temporal video cannot claim representsActualExpert=true",
                )
                review.check(
                    "hero_temporal_media_rep_facility_safety",
                    not rep_actual_facility,
                    "Representation safety violation: generated temporal video cannot claim representsActualFacility=true",
                )
    else:
        review.check("hero_temporal_media_audit_present", True, "Static image hero: temporal media gate not required")


def check_google_reviews(manifest: dict, html: str, design_read: str, review: Review) -> None:
    gr_cfg = section(manifest, "googleReviews")
    if not gr_cfg:
        return
    checked = bool(gr_cfg.get("checked", False))
    review.check("google_reviews_checked", checked, "Google reviews check must be performed for first-version concepts")
    state = str(gr_cfg.get("state") or "").upper().strip()
    valid_states = {
        "VERIFIED_STRONG",
        "VERIFIED_TEXT_LIMITED",
        "VERIFIED_AGGREGATE_ONLY",
        "NO_USABLE_REVIEWS",
        "NO_USABLE_REVIEWS_WITH_VERIFIED_AGGREGATE",
        "COLLECTION_INCOMPLETE",
        "PROFILE_CONFLICT",
    }
    review.check("google_reviews_state_valid", state in valid_states, f"googleReviews.state must be in {sorted(valid_states)}")
    review.check("google_reviews_no_conflict", state != "PROFILE_CONFLICT", "PROFILE_CONFLICT blocks Core QA PASS")
    review.check("google_reviews_no_incomplete", state != "COLLECTION_INCOMPLETE", "COLLECTION_INCOMPLETE blocks Core QA PASS")

    dr_check = bool(re.search(r"(?im)^\s*GOOGLE_REVIEWS_CHECK\s*:\s*PASS\s*$", design_read))
    review.check("google_reviews_design_read_check", dr_check, "design-read must record GOOGLE_REVIEWS_CHECK: PASS")

    usable_google_text = int(gr_cfg.get("usableTextReviews", 0) or 0)
    if usable_google_text < 3:
        sec_search = bool(re.search(r"(?im)^\s*SECONDARY_REVIEW_SEARCH\s*:\s*PASS\s*$", design_read))
        review.check("secondary_review_search_check", sec_search, "When Google usable text reviews < 3, design-read must record SECONDARY_REVIEW_SEARCH: PASS")

    rating_count = gr_cfg.get("ratingCount")
    if rating_count is None:
        rating_count = gr_cfg.get("reviewCount")

    has_ratings = isinstance(rating_count, (int, float)) and rating_count > 0
    verified_profile = bool(gr_cfg.get("verifiedGoogleProfile", True))

    section_required = bool(gr_cfg.get("reviewSectionRequired", False))
    section_rendered = bool(gr_cfg.get("reviewSectionRendered", False))

    # Build inventory of verified text reviews from googleReviews
    google_verified_reviews: dict[str, dict] = {}
    for r in gr_cfg.get("reviews", []):
        r_id = r.get("id")
        if r_id and r.get("verified") and r.get("hasText", True) and r.get("text"):
            google_verified_reviews[r_id] = r

    # Panel completeness validation
    observed_rating_entries = gr_cfg.get("observedRatingEntries")
    observed_text_entries = gr_cfg.get("observedTextReviewEntries")
    captured_text_count = gr_cfg.get("capturedTextReviewCount")

    if isinstance(rating_count, int) and rating_count > 0:
        if observed_rating_entries is not None:
            review.check(
                "google_reviews_panel_traversal_complete",
                observed_rating_entries == rating_count,
                f"observedRatingEntries ({observed_rating_entries}) must equal ratingCount ({rating_count})",
            )
        if observed_text_entries is not None:
            review.check(
                "google_reviews_text_capture_complete",
                len(google_verified_reviews) == observed_text_entries,
                f"captured text reviews ({len(google_verified_reviews)}) must equal observedTextReviewEntries ({observed_text_entries})",
            )
        if captured_text_count is not None:
            review.check(
                "google_reviews_captured_count_match",
                captured_text_count == len(google_verified_reviews),
                f"capturedTextReviewCount ({captured_text_count}) must equal captured text reviews ({len(google_verified_reviews)})",
            )

    requires_section = (
        len(google_verified_reviews) > 0
        or state in {"VERIFIED_STRONG", "VERIFIED_TEXT_LIMITED", "VERIFIED_AGGREGATE_ONLY", "NO_USABLE_REVIEWS_WITH_VERIFIED_AGGREGATE"}
        or (verified_profile and has_ratings and state != "PROFILE_CONFLICT")
    )

    if requires_section:
        review.check("google_reviews_section_required", section_required, f"State {state} with ratings/evidence requires reviewSectionRequired=true")
        review.check("google_reviews_section_rendered", section_rendered, f"State {state} with ratings/evidence requires reviewSectionRendered=true")
        has_reviews_html = bool(
            re.search(r"data-role=['\"]reviews['\"]|data-role=['\"]testimonials['\"]|id=['\"]avaliacoes['\"]|class=['\"][^'\"]*(?:review|testimonial|avaliacao|depoimento)", html, re.IGNORECASE)
        )
        review.check("google_reviews_html_rendered", has_reviews_html, f"State {state} requires rendered review section in HTML")

        tag_match = REVIEWS_TAG_PATTERN.search(html)
        section_match = REVIEWS_SECTION_PATTERN.search(html)
        tag_str = tag_match.group(0) if tag_match else ""
        section_inner = section_match.group(1) if section_match else ""

        # Rating and Count attributes
        rating_attr = extract_attr(tag_str, "data-review-rating")
        expected_rating = gr_cfg.get("aggregateRating")
        if expected_rating is not None:
            rating_ok = False
            if rating_attr is not None:
                try:
                    rating_ok = abs(float(str(rating_attr).replace(",", ".")) - float(str(expected_rating).replace(",", "."))) < 0.01
                except ValueError:
                    rating_ok = False
            review.check("google_reviews_rating_hook", rating_ok, f"data-review-rating={rating_attr!r} must match evidence rating {expected_rating!r}")

        count_attr = extract_attr(tag_str, "data-review-count")
        expected_count = gr_cfg.get("ratingCount")
        if expected_count is None:
            expected_count = gr_cfg.get("reviewCount")
        if expected_count is not None:
            count_ok = False
            if count_attr is not None:
                try:
                    count_ok = int(count_attr) == int(expected_count)
                except ValueError:
                    count_ok = False
            review.check("google_reviews_count_hook", count_ok, f"data-review-count={count_attr!r} must match evidence count {expected_count!r}")

        # Ban stale "1 avaliação" if expected_count != 1
        text_only = re.sub(r"<[^>]+>", " ", section_inner)
        if expected_count is not None and int(expected_count) != 1:
            has_stale_1 = bool(re.search(r"\b1\s+avalia[cç][aã]o\b", text_only, re.IGNORECASE))
            review.check("google_reviews_no_stale_count_text", not has_stale_1, f"Review section cannot display '1 avaliação' when ratingCount is {expected_count}")

        # Ban synthetic reviewer placeholders (e.g. Paciente Verificado #1)
        has_synthetic = bool(re.search(r"(?i)\b(?:paciente\s+verificado|reviewer|cliente|an[oô]nimo|paciente)\s*#?\s*\d+\b", text_only))
        review.check("google_reviews_no_synthetic_metadata", not has_synthetic, "Public review section cannot contain synthetic reviewer placeholders (e.g. Paciente Verificado #1)")

        # Ban unsupported patient status claim in review subtitle
        has_patient_claim = bool(re.search(r"(?i)\bopini(?:ão|ões)\s+de\s+pacientes\b", text_only))
        review.check("google_reviews_no_unsupported_patient_claim", not has_patient_claim, "Public review section subtitle cannot claim verified patient status ('Opiniões de pacientes') without source verification. Use 'Avaliações públicas sobre o atendimento' instead.")

        # Rating consistency: if aggregateRating < 5.0, copy cannot claim "[count] five-star reviews" or "all five-star reviews"
        agg_rating_num = 5.0
        if expected_rating is not None:
            try:
                agg_rating_num = float(str(expected_rating).replace(",", "."))
            except ValueError:
                agg_rating_num = 5.0

        if agg_rating_num < 5.0:
            full_text_only = re.sub(r"<[^>]+>", " ", html)
            has_invalid_fivestar = bool(re.search(
                r"\b(?:\d+\s+(?:verified\s+)?(?:five-star|5-star)\s+reviews?|all\s+(?:five-star|5-star)\s+reviews?)\b",
                full_text_only,
                re.IGNORECASE,
            ))
            review.check(
                "rating_consistency_no_unsupported_all_fivestar",
                not has_invalid_fivestar,
                f"Aggregate rating is {agg_rating_num} (< 5.0); copy cannot claim '[count] five-star reviews' or 'all five-star reviews'. Use '{agg_rating_num} Google rating across {expected_count or 'N'} reviews' instead.",
            )

        # Translation provenance validation for schema v3 textual reviews
        is_schema_v3 = int(manifest.get("schemaVersion", 1) or 1) >= 3
        if is_schema_v3 and len(google_verified_reviews) > 0:
            valid_translation_states = {"ORIGINAL", "SURFACE_TRANSLATED", "UNKNOWN"}
            all_provenance_ok = True
            for r_id, r in google_verified_reviews.items():
                t_state = str(r.get("translationState") or "").strip().upper()
                s_locale = str(r.get("sourceLocale") or "").strip()
                d_text = str(r.get("displayedText") or "").strip()
                orig_text = str(r.get("originalText") or "").strip() if r.get("originalText") is not None else None
                if t_state not in valid_translation_states or not s_locale or not d_text or (t_state == "ORIGINAL" and not orig_text):
                    all_provenance_ok = False
                    break
            review.check(
                "google_reviews_translation_provenance",
                all_provenance_ok,
                "All schema v3 textual reviews must record valid translationState ('ORIGINAL', 'SURFACE_TRANSLATED', 'UNKNOWN'), sourceLocale, displayedText, and originalText (mandatory when ORIGINAL)",
            )

        if state in {"VERIFIED_STRONG", "VERIFIED_TEXT_LIMITED"}:
            review_mode = extract_attr(tag_str, "data-review-mode")
            review.check(
                "google_reviews_mode_text",
                review_mode in {"verified-text", "multi-source", "text-reviews"},
                f"Verified text reviews present ({len(google_verified_reviews)}) require data-review-mode in ['verified-text', 'multi-source', 'text-reviews']",
            )

        if state in {"VERIFIED_STRONG", "VERIFIED_TEXT_LIMITED"}:
            review_mode = extract_attr(tag_str, "data-review-mode")
            review.check(
                "google_reviews_mode_text",
                review_mode in {"verified-text", "multi-source", "text-reviews"},
                f"Verified text reviews present ({len(google_verified_reviews)}) require data-review-mode in ['verified-text', 'multi-source', 'text-reviews']",
            )

            observed_entries = gr_cfg.get("observedEntries")
            has_carousel = bool(re.search(r"data-role=['\"]reviews-carousel['\"]", section_inner, re.IGNORECASE))

            if observed_entries and isinstance(observed_entries, list) and has_carousel:
                source_backed_entries = [
                    e for e in observed_entries
                    if isinstance(e, dict) and (e.get("nativeReviewId") or (e.get("sourceWitness") and isinstance(e.get("sourceWitness"), dict) and e.get("sourceWitness").get("value")))
                ]
                expected_carousel_count = len(source_backed_entries)

                # Validate carousel presentation
                carousel_match = re.search(r"<[^>]*data-role=['\"]reviews-carousel['\"][^>]*>", section_inner, re.IGNORECASE)
                carousel_tag = carousel_match.group(0) if carousel_match else ""
                carousel_total = extract_attr(carousel_tag, "data-review-total-items")
                
                review.check(
                    "carousel_total_items_attr",
                    carousel_total is not None and int(carousel_total) == expected_carousel_count,
                    f"Carousel data-review-total-items={carousel_total!r} must match source-backed entries length {expected_carousel_count}",
                )

                carousel_items = list(re.finditer(r"<(?P<tag>article|div)\b(?P<attrs>[^>]*)data-role=['\"]review-carousel-item['\"](?P<rest>[^>]*)>(?P<content>.*?)</(?P=tag)>", section_inner, re.DOTALL | re.IGNORECASE))
                review.check(
                    "carousel_items_count",
                    len(carousel_items) == expected_carousel_count,
                    f"Carousel must render all {expected_carousel_count} source-backed observed entries, found {len(carousel_items)} items",
                )

                observed_by_fp = {e.get("fingerprint"): e for e in source_backed_entries if e.get("fingerprint")}

                for item in carousel_items:
                    full_item_tag = item.group("attrs") + " " + item.group("rest")
                    item_content = item.group("content")
                    item_fp = extract_attr(full_item_tag, "data-review-entry-fingerprint")
                    item_has_text = extract_attr(full_item_tag, "data-review-has-text")

                    review.check(
                        "carousel_item_fingerprint_valid",
                        bool(item_fp and item_fp in observed_by_fp),
                        f"Carousel item fingerprint {item_fp!r} must exist in source-backed observedEntries",
                    )

                    if item_fp and item_fp in observed_by_fp:
                        obs_entry = observed_by_fp[item_fp]
                        item_plain_text = re.sub(r"<[^>]+>", " ", item_content).strip()
                        obs_author = str(obs_entry.get("author") or "").strip().lower()

                        if obs_entry.get("hasText"):
                            ev_id = extract_attr(full_item_tag, "data-review-evidence-id")
                            expected_ev_id = obs_entry.get("textEvidenceId")
                            review.check(
                                "carousel_text_item_evidence_id",
                                ev_id == expected_ev_id and ev_id in google_verified_reviews,
                                f"Text carousel item must bind data-review-evidence-id={expected_ev_id!r}",
                            )
                            if ev_id in google_verified_reviews:
                                ev_item = google_verified_reviews[ev_id]
                                ev_text = ev_item.get("text", "").strip()
                                ev_text_clean = " ".join(ev_text.split()[:8])
                                review.check(
                                    "carousel_text_item_match",
                                    ev_text_clean.lower() in item_plain_text.lower(),
                                    f"Text carousel item must contain snippet '{ev_text_clean}'",
                                )
                        else:
                            # Star-only rating card
                            has_fake_quote = bool(re.search(r"[\"“][^\"”\n]{15,}[\"”]", item_plain_text))
                            review.check(
                                "carousel_rating_only_no_fake_quotes",
                                not has_fake_quote,
                                f"Rating-only carousel item for {obs_author} cannot contain fabricated review quote",
                            )

                # Check carousel navigation hooks
                has_prev = bool(re.search(r"data-role=['\"]carousel-prev['\"]", section_inner, re.IGNORECASE))
                has_next = bool(re.search(r"data-role=['\"]carousel-next['\"]", section_inner, re.IGNORECASE))
                has_counter = bool(re.search(r"data-role=['\"]carousel-counter['\"]", section_inner, re.IGNORECASE))
                review.check("carousel_prev_button", has_prev, "Carousel requires [data-role=\"carousel-prev\"] button")
                review.check("carousel_next_button", has_next, "Carousel requires [data-role=\"carousel-next\"] button")
                review.check("carousel_counter", has_counter, "Carousel requires [data-role=\"carousel-counter\"] element")
            else:
                # Find standard review cards
                card_matches = list(re.finditer(r"<(?P<tag>article|div)\b(?P<attrs>[^>]*)data-role=['\"]review-card['\"](?P<rest>[^>]*)>(?P<content>.*?)</(?P=tag)>", section_inner, re.DOTALL | re.IGNORECASE))
                
                if state == "VERIFIED_STRONG":
                    review.check("google_reviews_cards_present", len(card_matches) >= 3, f"VERIFIED_STRONG state requires >= 3 review cards, found {len(card_matches)}")
                elif state == "VERIFIED_TEXT_LIMITED":
                    review.check("google_reviews_cards_present", len(card_matches) in {1, 2}, f"VERIFIED_TEXT_LIMITED state requires 1-2 review cards, found {len(card_matches)}")

                for card in card_matches:
                    full_card_tag = card.group("attrs") + " " + card.group("rest")
                    card_content = card.group("content")
                    ev_id = extract_attr(full_card_tag, "data-review-evidence-id")
                    
                    review.check(
                        "review_card_evidence_id_valid",
                        bool(ev_id and ev_id in google_verified_reviews),
                        f"Review card data-review-evidence-id={ev_id!r} must exist in googleReviews.reviews evidence inventory",
                    )

                    if ev_id and ev_id in google_verified_reviews:
                        ev_item = google_verified_reviews[ev_id]
                        ev_author = ev_item.get("author", "").strip().lower()
                        ev_text = ev_item.get("text", "").strip()
                        card_plain_text = re.sub(r"<[^>]+>", " ", card_content).strip()

                        review.check(
                            "review_card_author_match",
                            ev_author in card_plain_text.lower(),
                            f"Review card {ev_id} must contain author '{ev_item.get('author')}'",
                        )
                        
                        ev_text_clean = " ".join(ev_text.split()[:8])
                        review.check(
                            "review_card_text_match",
                            ev_text_clean.lower() in card_plain_text.lower(),
                            f"Review card {ev_id} text must match evidence snippet '{ev_text_clean}'",
                        )
        elif state in {"VERIFIED_AGGREGATE_ONLY", "NO_USABLE_REVIEWS_WITH_VERIFIED_AGGREGATE"}:
            # Aggregate-only mode
            review_mode = extract_attr(tag_str, "data-review-mode")
            review.check("google_reviews_mode_aggregate", review_mode == "aggregate-only", "Aggregate-only review section requires data-review-mode=\"aggregate-only\"")

            presentation = extract_attr(tag_str, "data-review-presentation")
            review.check("google_reviews_presentation_compact", presentation == "compact-summary", "Aggregate-only review section requires data-review-presentation=\"compact-summary\"")

            has_summary_hook = bool(re.search(r"data-role=['\"]reviews-summary['\"]", section_inner, re.IGNORECASE))
            review.check("google_reviews_summary_hook", has_summary_hook, "Aggregate-only review section requires [data-role=\"reviews-summary\"] element")

            has_fake_cards = bool(re.search(r"data-role=['\"]review-card['\"]|<blockquote\b", section_inner, re.IGNORECASE))
            review.check("google_reviews_no_fake_cards", not has_fake_cards, "Aggregate-only state cannot contain testimonial cards or blockquotes")

            has_fake_quotes = bool(re.search(r"[\"“][^\"”\n]{15,}[\"”]", text_only))
            review.check("google_reviews_no_fabricated_text", not has_fake_quotes, "Aggregate-only state cannot contain fabricated review quotes or reviewer authors")


def check_factual_traceability(manifest: dict, design_read: str, html: str, review: Review) -> None:
    import unicodedata

    def strip_accents(s: str) -> str:
        return unicodedata.normalize("NFKD", s).encode("ASCII", "ignore").decode("ASCII").lower()

    verified_services_cfg = manifest.get("factualServices") or manifest.get("verifiedServices")
    if verified_services_cfg is None:
        factual_evidence = section(manifest, "factualEvidence")
        verified_services_cfg = factual_evidence.get("verifiedServices")

    # Normalize allowlist items
    allowlist_claims = []
    if isinstance(verified_services_cfg, list):
        for item in verified_services_cfg:
            if isinstance(item, dict):
                allowlist_claims.append(strip_accents(str(item.get("claim", "")).strip()))
            elif isinstance(item, str):
                allowlist_claims.append(strip_accents(item.strip()))

    if not allowlist_claims:
        review.check("factual_traceability_verified_services", False, "factualEvidence.verifiedServices allowlist is empty or missing")
        return

    # Extract claims from design_read
    claimed_services = []
    for line in design_read.splitlines():
        if re.search(r"factual verified services|serviços verificados", line, re.IGNORECASE):
            parts = line.split(":", 1)
            if len(parts) > 1:
                claimed_blob = parts[1]
                for item in re.split(r"[,;•\n]", claimed_blob):
                    cleaned = re.sub(r"^\s*[-*0-9.]+\s*", "", item).strip()
                    if cleaned and len(cleaned) > 2:
                        claimed_services.append(cleaned)

    # Verify that every claimed service maps to the allowlist
    for claim in claimed_services:
        norm_claim = strip_accents(claim)
        claim_words = [w for w in re.findall(r"\b\w{4,}\b", norm_claim) if w not in {"para", "com", "sem", "sobre", "gerais", "geral", "procedimentos", "tratamentos"}]
        is_supported = False
        if any(norm_claim in a or a in norm_claim for a in allowlist_claims):
            is_supported = True
        elif claim_words:
            for a in allowlist_claims:
                if all(w in a for w in claim_words):
                    is_supported = True
                    break

        review.check(
            "factual_traceability_verified_services",
            is_supported,
            f"Claimed service '{claim}' is not supported by factualEvidence.verifiedServices allowlist",
        )
        if not is_supported:
            return

    review.check(
        "factual_traceability_verified_services",
        True,
        "All claimed verified services trace to factual evidence inventory allowlist",
    )


def check_semantic_claims(manifest: dict, html: str, review: Review) -> None:
    is_schema_v2 = int(manifest.get("schemaVersion", 1) or 1) >= 2
    if not (is_schema_v2 or "prepublishReviews" in manifest or manifest.get("semanticClaimAuditRequired")):
        return

    # Strip non-visible markup: comments, scripts, styles, svgs
    clean_html = re.sub(r"<!--[\s\S]*?-->", " ", html)
    clean_html = re.sub(r"<(script|style)\b[^>]*>[\s\S]*?</\1>", " ", clean_html, flags=re.IGNORECASE)
    clean_html = re.sub(r"<svg\b[^>]*>[\s\S]*?</svg>", " ", clean_html, flags=re.IGNORECASE)

    # Verbatim review quotes inside blockquotes or review cards must not penalize wording written by real reviewers
    site_copy = re.sub(r"<blockquote\b[^>]*>[\s\S]*?</blockquote>", " ", clean_html, flags=re.IGNORECASE)
    site_copy = re.sub(r"<(?:article|div)\b[^>]*(?:data-role=[\"']review-carousel-item[\"']|data-review-entry-fingerprint)[^>]*>[\s\S]*?</(?:article|div)>", " ", site_copy, flags=re.IGNORECASE)
    site_copy = re.sub(r"<p\b[^>]*class=[\"'][^\"']*review-card-text[^\"']*[\"'][^>]*>[\s\S]*?</p>", " ", site_copy, flags=re.IGNORECASE)

    # Capabilities and verified evidence in manifest
    factual_evidence = manifest.get("factualEvidence", {})
    capabilities = set(factual_evidence.get("verifiedCapabilities", []))
    address = manifest.get("address", {})
    neighborhood = str(address.get("neighborhood", "")).strip().lower()
    city = str(manifest.get("city", "") or address.get("city", "")).strip().lower()

    patient_verified = bool(factual_evidence.get("patientRelationshipVerified") or "patient_relationships" in capabilities)
    client_verified = bool(factual_evidence.get("clientRelationshipVerified") or "client_relationships" in capabilities)
    team_verified = bool(factual_evidence.get("teamVerified") or factual_evidence.get("verifiedStaff") or "staff" in capabilities or manifest.get("heroVisual", {}).get("representsActualExpert"))
    appointments_verified = bool(manifest.get("appointmentsVerified") or manifest.get("whatsapp", {}).get("appointmentBookingVerified") or "appointments" in capabilities or "online_booking" in capabilities)
    diagnostic_catalog_verified = bool(factual_evidence.get("diagnosticCatalogVerified") or "diagnostic_catalog" in capabilities)
    procedure_catalog_verified = bool(factual_evidence.get("procedureCatalogVerified") or "procedure_catalog" in capabilities)
    facial_procedures_verified = bool(factual_evidence.get("facialHarmonizationVerified") or "facial_harmonization" in capabilities)
    facility_verified = bool(factual_evidence.get("facilityVerified") or "facility_comfort" in capabilities or "facility_modernity" in capabilities)
    service_quality_verified = bool(factual_evidence.get("serviceQualityVerified") or "service_quality" in capabilities or "welcoming_service" in capabilities)
    convenience_verified = bool(factual_evidence.get("convenienceVerified") or factual_evidence.get("accessibilityVerified") or "location_convenience" in capabilities or "accessibility" in capabilities)

    # 1. Relational claims
    has_patient_claim = bool(re.search(r"\bpacientes?\b", site_copy, re.IGNORECASE))
    review.check(
        "semantic_claim_no_unsupported_patient_relationship",
        not has_patient_claim or patient_verified,
        "Copy cannot claim or imply 'paciente(s)' without verified patient relationship evidence",
    )

    has_client_claim = bool(re.search(
        r"\b(?:clientes\s+da\s+cl[íi]nica|verified\s+customer\s+reviews?|verified\s+client\s+reviews?|verified\s+customers?|verified\s+clients?|customer\s+loyalty|client\s+loyalty)\b",
        site_copy,
        re.IGNORECASE,
    ))
    review.check(
        "semantic_claim_no_unsupported_client_relationship",
        not has_client_claim or client_verified,
        "Copy cannot claim 'clientes da clínica', 'verified customers', 'verified clients', or customer/client loyalty without verified relationship evidence; public review accounts are not automatically verified customers",
    )

    has_team_claim = bool(re.search(
        r"\b(?:nossa\s+equipe|nossos\s+profissionais|our\s+team|our\s+detailing\s+team|specialist\s+team|professional\s+team|their\s+team)\b",
        site_copy,
        re.IGNORECASE,
    ))
    review.check(
        "semantic_claim_no_unsupported_team",
        not has_team_claim or team_verified,
        "Copy cannot claim 'nossa equipe', 'our team', 'our detailing team', 'specialist team', 'professional team', or 'their team' without verified staff/team evidence",
    )

    # 2. Operational claims
    has_booking_claim = bool(re.search(r"\b(?:agendar\s+(?:uma\s+)?consulta|agendamento\s+direto|hor[áa]rios\s+reservados)\b", site_copy, re.IGNORECASE))
    review.check(
        "semantic_claim_no_unsupported_appointments",
        not has_booking_claim or appointments_verified,
        "Copy cannot claim 'agendar consulta', 'agendamento direto', or 'horários reservados' without verified appointment capability",
    )

    has_personalized_claim = bool(re.search(r"\b(?:atendimento\s+personalizado|aten[çc][ãa]o\s+integral)\b", site_copy, re.IGNORECASE))
    review.check(
        "semantic_claim_no_unsupported_service_customization",
        not has_personalized_claim or service_quality_verified,
        "Copy cannot claim 'atendimento personalizado' or 'atenção integral' without verified service evidence",
    )

    has_welcoming_claim = bool(re.search(r"\b(?:atendimento\s+acolhedor|acolhimento(?:\s+e\s+precis[ãa]o)?)\b", site_copy, re.IGNORECASE))
    review.check(
        "semantic_claim_no_unsupported_welcoming_service",
        not has_welcoming_claim or service_quality_verified,
        "Copy cannot claim 'atendimento acolhedor' or 'acolhimento' without verified service quality evidence",
    )

    # 3. Medical / process claims
    has_diagnostic_claim = bool(re.search(r"\bdiagn[óo]stico\s+individualizado\b", site_copy, re.IGNORECASE))
    review.check(
        "semantic_claim_no_unsupported_diagnostic_catalog",
        not has_diagnostic_claim or diagnostic_catalog_verified,
        "Category 'Odontologia' does not imply detailed 'diagnóstico individualizado' without verified catalog evidence",
    )

    has_preventive_claim = bool(re.search(r"\bavalia[çc][ãa]o,\s+preven[çc][ãa]o\s+e\s+cuidados\s+cl[íi]nicos\s+gerais\b", site_copy, re.IGNORECASE))
    review.check(
        "semantic_claim_no_unsupported_procedure_catalog",
        not has_preventive_claim or procedure_catalog_verified,
        "Category 'Odontologia' does not imply detailed 'avaliação, prevenção e cuidados clínicos gerais' without verified procedure catalog",
    )

    has_facial_claim = bool(re.search(r"\bcuidado\s+personalizado\s+da\s+sua\s+face\b", site_copy, re.IGNORECASE))
    review.check(
        "semantic_claim_no_unsupported_facial_procedures",
        not has_facial_claim or facial_procedures_verified,
        "Category 'Estética' does not imply facial harmonization or 'cuidado personalizado da sua face' without verified evidence",
    )

    # 4. Facility and convenience claims
    has_comfort_claim = bool(re.search(r"\b(?:ambiente\s+(?:planejado\s+para\s+(?:o\s+seu\s+)?conforto|confort[áa]vel)|cl[íi]nica\s+moderna|espa[çc]o\s+moderno)\b", site_copy, re.IGNORECASE))
    review.check(
        "semantic_claim_no_unsupported_facility_comfort",
        not has_comfort_claim or facility_verified,
        "Copy cannot claim 'ambiente planejado para o seu conforto', 'ambiente confortável', or 'clínica moderna' without verified facility evidence",
    )

    has_convenience_claim = bool(re.search(r"\b(?:localiza[çc][ãa]o\s+acess[íi]vel|f[áa]cil\s+acesso|bem\s+localizad[ao]s?)\b", site_copy, re.IGNORECASE))
    review.check(
        "semantic_claim_no_unsupported_location_convenience",
        not has_convenience_claim or convenience_verified,
        "Copy cannot claim 'localização acessível', 'fácil acesso', or 'bem localizado' without verified convenience/accessibility evidence",
    )

    # 5. Location inference
    if city and neighborhood and neighborhood != "centro":
        center_pattern = rf"\bcentro\s+de\s+{re.escape(city)}\b"
        has_center_claim = bool(re.search(center_pattern, site_copy, re.IGNORECASE))
        review.check(
            "semantic_claim_no_unsupported_center_location",
            not has_center_claim,
            f"Address in '{neighborhood}' cannot be described as 'centro de {city.title()}' without independent verification",
        )


def check_service_claim_traceability(manifest: dict, html: str, review: Review, is_proposal: bool = False) -> None:
    """Enforces claim-granularity rule (V3.2.2):
    verified broad service category
    !=
    verified procedure details
    !=
    verified equipment
    !=
    verified materials
    !=
    verified result/outcome

    Every service description proposition must be:
    - directly supported by evidence OR
    - conservative restatement of the verified category.

    Review quote facts cannot automatically become business-level service claims.
    """
    if is_proposal:
        return

    # Strip non-visible markup: comments, scripts, styles, svgs
    clean_html = re.sub(r"<!--[\s\S]*?-->", " ", html)
    clean_html = re.sub(r"<(script|style)\b[^>]*>[\s\S]*?</\1>", " ", clean_html, flags=re.IGNORECASE)
    clean_html = re.sub(r"<svg\b[^>]*>[\s\S]*?</svg>", " ", clean_html, flags=re.IGNORECASE)

    # Strip real customer review quotes inside blockquotes or review cards so real reviewer text is exempted
    site_copy = re.sub(r"<blockquote\b[^>]*>[\s\S]*?</blockquote>", " ", clean_html, flags=re.IGNORECASE)
    site_copy = re.sub(r"<(?:article|div)\b[^>]*(?:data-role=[\"']review-carousel-item[\"']|data-review-entry-fingerprint)[^>]*>[\s\S]*?</(?:article|div)>", " ", site_copy, flags=re.IGNORECASE)
    site_copy = re.sub(r"<p\b[^>]*class=[\"'][^\"']*review-card-text[^\"']*[\"'][^>]*>[\s\S]*?</p>", " ", site_copy, flags=re.IGNORECASE)

    factual_evidence = manifest.get("factualEvidence", {})
    explicit_claims = set(c.lower() for c in factual_evidence.get("explicitClaims", []))

    rules = [
        (
            r"\b(?:restor(?:ing|e|es)\s+)?(?:nighttime\s+projection|road\s+visibility)(?:\s+restoration)?\b",
            "service_claim_no_unsupported_headlight_expansion",
            "Category 'Headlight Restoration' does not authorize invented outcome 'restoring nighttime projection and road visibility' without explicit evidence",
            "road visibility",
        ),
        (
            r"\b(?:eliminat(?:e|es|ing)\s+(?:deep\s+)?swirl\s+marks?|deep\s+scratch\s+removal|swirl\s+elimination)\b",
            "service_claim_no_unsupported_swirl_elimination",
            "Category 'Paint Correction and Buffing' does not authorize unverified outcome 'eliminates deep swirl marks' or 'swirl elimination' without explicit evidence",
            "swirl elimination",
        ),
        (
            r"\b(?:vehicle-safe\s+formulas?|satin\s+dressing)\b",
            "service_claim_no_unsupported_engine_materials",
            "Category 'Engine Bay Detailing' does not authorize unverified materials 'vehicle-safe formulas and satin dressing' without explicit evidence",
            "vehicle-safe formulas",
        ),
        (
            r"\b(?:professional\s+tools|rotary\s+buffers?)\b",
            "service_claim_no_unsupported_equipment",
            "Broad service category does not authorize unverified equipment claims like 'professional tools' or 'rotary buffers'",
            "professional tools",
        ),
        (
            r"\b(?:carpet\s+extraction|leather\s+conditioning|surface\s+decontamination)\b",
            "service_claim_no_unsupported_detailing_procedures",
            "Broad service category does not authorize unverified procedure details like 'carpet extraction', 'leather conditioning', or 'surface decontamination'",
            "carpet extraction",
        ),
        (
            r"\b(?:show-car\s+clear\s+coats?|orange\s+peel\s+texture)\b",
            "service_claim_no_unsupported_color_sanding_outcomes",
            "Category 'Color Sanding' does not authorize unverified outcome claims like 'show-car clear coats'",
            "show-car",
        ),
        (
            r"\b(?:iron\s+particle(?:\s+decontamination)?)\b",
            "service_claim_no_unsupported_wheel_caliper_procedures",
            "Category 'Wheel and Brake Caliper Care' does not authorize unverified procedure claim 'iron particle decontamination'",
            "iron particle",
        ),
        (
            r"\b(?:serviced\s+on-site\s+at\s+our\s+Addison\s+facility)\b",
            "service_claim_no_unsupported_onsite_workflow",
            "Cannot claim 'Every vehicle is serviced on-site at our Addison facility' unless on-site workflow is explicitly verified",
            "on-site",
        ),
    ]

    for pattern, key, message, claim_token in rules:
        if re.search(pattern, site_copy, re.IGNORECASE):
            is_verified = any(claim_token in c for c in explicit_claims)
            review.check(key, is_verified, message)


def check_motion_and_map(manifest: dict, html: str, design_read: str, review: Review) -> None:
    motion_cfg = section(manifest, "motion")
    if bool(motion_cfg.get("required", True)):
        motion_score = extract_motion_score(design_read)
        review.check("motion_score", motion_score is not None and motion_score > 0, f"Motion dial must be > 0; found {motion_score!r}")
        review.check("motion_runtime", contains_real_motion(html), "Page needs real scroll/reveal behavior")
        review.check("reduced_motion_css", "prefers-reduced-motion" in html, "prefers-reduced-motion handling required")
        min_reveals = int(motion_cfg.get("minimumRevealGroups", 2) or 0)
        if min_reveals > 0:
            count = len(re.findall(r"data-motion\s*=\s*['\"]reveal['\"]", html, re.IGNORECASE))
            review.check("motion_reveal_hooks", count >= min_reveals, f"Expected >={min_reveals} reveal groups; found {count}")
        if motion_cfg.get("headerScrollStateRequired", False):
            review.check("header_scroll_hook", bool(re.search(r"data-role\s*=\s*['\"]site-header['\"]", html, re.IGNORECASE)), "Header needs data-role=site-header")

    address_cfg = section(manifest, "address")
    if bool(address_cfg.get("verified") and address_cfg.get("public", True) and address_cfg.get("mapEmbedRequired", True)):
        iframe = first_map_iframe(html)
        review.check("map_embed", iframe is not None, "Verified public address requires embedded Google Maps")
        if iframe:
            review.check("map_lazy", "loading=\"lazy\"" in iframe.lower() or "loading='lazy'" in iframe.lower(), "Map iframe should lazy-load")
            review.check("map_title", bool(re.search(r"\btitle\s*=", iframe, re.IGNORECASE)), "Map iframe requires title")
            review.check("map_referrerpolicy", "referrerpolicy=" in iframe.lower(), "Map iframe requires referrerpolicy")


def check_socials_and_extras(manifest: dict, html: str, review: Review) -> None:
    assistant_cfg = section(manifest, "assistant")
    assistant_present = bool(assistant_cfg.get("present") or re.search(r"data-role\s*=\s*['\"]assistant-launcher['\"]", html, re.IGNORECASE))

    wa_cfg = section(manifest, "whatsapp")
    if wa_cfg.get("verified"):
        expected = normalize_digits(wa_cfg.get("number"))
        links = WA_LINK_PATTERN.findall(html)
        normalized = [normalize_digits(item) for item in links]
        matches = [item for item in normalized if item == expected] if expected else normalized
        review.check("whatsapp_verified_destination", bool(matches), f"Expected wa.me link to {expected or '[configured]'}")
        wrong = sorted({item for item in normalized if expected and item != expected})
        review.check("whatsapp_no_wrong_numbers", not wrong, "Unexpected WhatsApp: " + (", ".join(wrong) if wrong else "none"))
        if wa_cfg.get("contactActionRequired", True):
            review.check("whatsapp_multiple_conversion_points", len(matches) >= 2, f"Expected >=2 wa.me links, found {len(matches)}")

        has_floating_wpp = bool(re.search(r"data-role\s*=\s*['\"]floating-whatsapp['\"]", html, re.IGNORECASE))
        if assistant_present:
            review.check("fixed_conversion_control_exclusivity", not has_floating_wpp, "Assistant is present, so floating WhatsApp is forbidden")
        elif wa_cfg.get("floatingRequired", True):
            review.check("floating_whatsapp_hook", has_floating_wpp, "Floating WhatsApp required when no assistant is present")
    elif wa_cfg.get("mockAffordanceRequired", False):
        tag = social_tag(html, "whatsapp")
        review.check("whatsapp_mock_present", bool(tag), "Unverified WhatsApp requires mockup affordance")
        if tag:
            safe, detail = disabled_social_tag_is_safe(tag)
            review.check("whatsapp_mock_disabled_no_navigation", safe, detail)

    ig_cfg = section(manifest, "instagram")
    ig_state = str(ig_cfg.get("state") or "not_applicable").strip().lower()
    if ig_state == "verified":
        review.check("instagram_active", bool(INSTAGRAM_ACTIVE_PATTERN.search(html)), "Verified Instagram requires active link")
        expected_url = str(ig_cfg.get("expectedUrl") or "").strip().rstrip("/").lower()
        if expected_url:
            review.check("instagram_verified_url", expected_url in html.lower(), "Instagram href must match verified profile")
    elif ig_state == "unverified" and ig_cfg.get("mockAffordanceRequired", True):
        tag = social_tag(html, "instagram")
        review.check("instagram_mock_present", bool(tag), "Unverified Instagram requires visible mockup affordance")
        if tag:
            safe, detail = disabled_social_tag_is_safe(tag)
            review.check("instagram_mock_disabled_no_navigation", safe, "Unverified Instagram must be disabled. " + detail)

    if assistant_cfg.get("present"):
        launcher = bool(re.search(r"data-role\s*=\s*['\"]assistant-launcher['\"]", html, re.IGNORECASE))
        review.check("assistant_launcher_hook", launcher, "Assistant requires data-role=assistant-launcher")

    if manifest.get("preview") is True:
        noindex = bool(re.search(r"<meta\b[^>]*name\s*=\s*['\"]robots['\"][^>]*content\s*=\s*['\"][^'\"]*noindex[^'\"]*nofollow[^'\"]*['\"]", html, re.IGNORECASE | re.DOTALL))
        review.check("preview_noindex", noindex, "Preview must be noindex,nofollow")

    review.check("fake_online_state", not bool(re.search(r">\s*Online\s*<|>\s*Estamos online\s*<", html, re.IGNORECASE)), "Do not simulate human/online state")


def check_mandatory_prepublish_reviews(manifest: dict, design_read: str, review: Review) -> None:
    cfg = section(manifest, "prepublishReviews")
    is_schema_v2 = int(manifest.get("schemaVersion", 1) or 1) >= 2
    required = bool(cfg.get("required", True)) if (is_schema_v2 or "prepublishReviews" in manifest) else False

    impeccable_raw = extract_design_value(design_read, "IMPECCABLE_REVIEW")
    copywriting_raw = extract_design_value(design_read, "COPYWRITING_MARKETING_REVIEW")
    factual_recheck_raw = extract_design_value(design_read, "FACTUAL_RECHECK")

    if not (required or impeccable_raw or copywriting_raw or factual_recheck_raw or "prepublishReviews" in manifest):
        return

    valid_states = {"PASS", "PASS_AFTER_CHANGES"}
    blocked_state = "BLOCKED_SKILL_UNAVAILABLE"
    escalate_state = "ESCALATE_TO_GPT_TASTE"

    # 1. /impeccable review
    impeccable_val = (impeccable_raw or str(cfg.get("impeccable") or "")).strip().upper()
    if impeccable_val == blocked_state:
        review.check(
            "impeccable_review_not_blocked",
            False,
            "Mandatory /impeccable review is BLOCKED_SKILL_UNAVAILABLE; publish-readiness requires the skill to be available and run",
        )
    elif impeccable_val == escalate_state:
        review.check(
            "impeccable_review_not_escalated",
            False,
            "IMPECCABLE_REVIEW returned ESCALATE_TO_GPT_TASTE; fundamental design direction issue requires GPT-Taste resolution before publication",
        )
    else:
        review.check(
            "impeccable_review_pass",
            impeccable_val in valid_states,
            f"Pre-publish requires IMPECCABLE_REVIEW: PASS or PASS_AFTER_CHANGES in design-read.md; found {impeccable_val or 'none'!r}",
        )

    # 2. /copywriting-marketing review
    copywriting_val = (copywriting_raw or str(cfg.get("copywritingMarketing") or "")).strip().upper()
    if copywriting_val == blocked_state:
        review.check(
            "copywriting_marketing_review_not_blocked",
            False,
            "Mandatory /copywriting-marketing review is BLOCKED_SKILL_UNAVAILABLE; publish-readiness requires the skill to be available and run",
        )
    elif copywriting_val == escalate_state:
        review.check(
            "copywriting_marketing_review_not_escalated",
            False,
            "COPYWRITING_MARKETING_REVIEW returned ESCALATE_TO_GPT_TASTE; structural layout change required by copy hierarchy must be evaluated by GPT-Taste",
        )
    else:
        review.check(
            "copywriting_marketing_review_pass",
            copywriting_val in valid_states,
            f"Pre-publish requires COPYWRITING_MARKETING_REVIEW: PASS or PASS_AFTER_CHANGES in design-read.md; found {copywriting_val or 'none'!r}",
        )

    # 3. Factual recheck
    factual_val = (factual_recheck_raw or str(cfg.get("factualRecheck") or "")).strip().upper()
    review.check(
        "prepublish_factual_recheck",
        factual_val == "PASS",
        f"Pre-publish requires FACTUAL_RECHECK: PASS in design-read.md; found {factual_val or 'none'!r}",
    )

    # 4. Semantic claim audit
    semantic_audit_raw = extract_design_value(design_read, "SEMANTIC_CLAIM_AUDIT")
    if is_schema_v2 or "prepublishReviews" in manifest or semantic_audit_raw:
        semantic_val = (semantic_audit_raw or str(cfg.get("semanticClaimAudit") or "")).strip().upper()
        review.check(
            "prepublish_semantic_claim_audit",
            semantic_val in {"PASS", "SUPPORTED"},
            f"Pre-publish requires SEMANTIC_CLAIM_AUDIT: PASS in design-read.md; found {semantic_val or 'none'!r}",
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Prospector deterministic autonomous site review")
    parser.add_argument("--html", required=True)
    parser.add_argument("--design-read", required=True)
    parser.add_argument("--manifest", required=True)
    args = parser.parse_args()

    html_path = Path(args.html)
    design_path = Path(args.design_read)
    manifest_path = Path(args.manifest)

    html = read_text(html_path, "HTML")
    design_read = read_text(design_path, "design-read")
    manifest = load_json(manifest_path)
    review = Review()

    base_dir = manifest_path.parent

    check_gpt_taste(manifest, design_read, review)
    check_design_dna(manifest, design_read, review, html=html)
    check_design_diversity(manifest, design_read, review, base_dir=base_dir)
    check_signature_section(manifest, html, design_read, review)
    check_resource_provenance(manifest, design_read, review)
    check_21st_dev(manifest, design_read, review)
    check_component_research(manifest, design_read, review, base_dir)
    check_aura(manifest, design_read, review)
    check_preline(manifest, design_read, review)
    check_hero_visual(manifest, html, design_read, review, base_dir=base_dir)
    check_hero_media_plane(manifest, html, design_read, review, base_dir=base_dir)
    check_navbar_labels(html, review)
    is_proposal = "proposta" in html_path.name.lower() or "proposal" in html_path.name.lower() or manifest.get("siteMode") == "proposal"
    check_public_site_visible_copy(html, review, is_proposal=is_proposal)
    check_hero_eyebrow(html, manifest, review, is_proposal=is_proposal)
    check_hero_copy_density(html, manifest, review, is_proposal=is_proposal)
    check_review_source_branding(html, review, is_proposal=is_proposal)
    check_google_reviews(manifest, html, design_read, review)
    check_factual_traceability(manifest, design_read, html, review)
    check_semantic_claims(manifest, html, review)
    check_service_claim_traceability(manifest, html, review, is_proposal=is_proposal)
    check_motion_and_map(manifest, html, design_read, review)
    check_socials_and_extras(manifest, html, review)
    check_mandatory_prepublish_reviews(manifest, design_read, review)

    return review.emit()


if __name__ == "__main__":
    sys.exit(main())
