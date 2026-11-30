"""Read-only, evidence-bound CRM visual-diversity gate. Independent visual judgment required."""
import json,re,hashlib,struct
from pathlib import Path
from urllib.parse import urlparse
from datetime import datetime,timezone
from component_research import file_ref

DIMENSIONS=("hero_composition","typography","palette","layout_geometry","section_sequence","navigation","motion_language")
FIELDS=("candidate_url","live_url","urlNova")
def require(ok,msg):
    if not ok: raise ValueError(msg)
def load_ref(ref):
    return json.loads(file_ref(ref).read_text(encoding="utf-8"))
def visual(ref,viewport,*,original_mock=False):
    p=file_ref(ref)
    with p.open("rb") as f: h=f.read(24)
    require(h[:8]==b"\x89PNG\r\n\x1a\n" and h[12:16]==b"IHDR","Visual evidence must be PNG")
    w,h=struct.unpack(">II",h[16:24])
    if viewport=="desktop":
        valid=w>=1000 and h>=600
    elif original_mock:
        # Native raster dimensions describe an image canvas, not CSS viewport width.
        valid=320<=w<=4096 and 500<=h<=8192 and h/w>=1.4
    else:
        valid=320<=w<=600 and h>=500
    require(valid,"Wrong visual evidence viewport")
    return ref["sha256"]
def compare(entry, *, phase_aware=False):
    require(isinstance(entry,dict) and set(entry.get("dimensions",{}))==set(DIMENSIONS),"All visual dimensions must be compared")
    require(all(v in ("distinct","similar","not_observed") for v in entry["dimensions"].values()),"Invalid dimension result")
    dims=entry["dimensions"]
    if phase_aware:
        require(all(dims[k]!="not_observed" for k in DIMENSIONS[:-1]),"Unobserved static dimension blocks design clearance")
        require(entry.get("motionBasis")=="proposed_not_runtime_verified","Pre-code motion must be explicitly labeled as intent")
        require(isinstance(entry.get("motionObservation"),str) and len(entry["motionObservation"].strip())>=30,"Concrete motion intent and limitations required")
    else:
        require("not_observed" not in dims.values(),"Unobserved dimension blocks design clearance")
    require(isinstance(entry.get("observations"),str) and len(entry["observations"].strip())>=30,"Concrete visual observations required")
    expected="STATIC_DISTINCT_RUNTIME_PENDING" if phase_aware else "DISTINCT"
    require(entry.get("verdict")==expected,"Repeated visual direction requires regeneration")
    # Prevent a nominal PASS over essentially the same structural grammar.
    require(sum(dims[k]=="distinct" for k in (DIMENSIONS[:-1] if phase_aware else DIMENSIONS))>=3 and any(entry["dimensions"][k]=="distinct" for k in ("hero_composition","layout_geometry","section_sequence")),"Insufficient structural diversity")
def audit(ref,run,candidate_artifact):
    report=load_ref(ref)
    require(report.get("schemaVersion") in (1,2) and report.get("leadSlug")==run["leadSlug"] and report.get("sourceManifestSha256")==run["sourceManifestSha256"],"Design history report must bind lead and source")
    phase_aware=report["schemaVersion"]==2
    if phase_aware:
        require(report.get("motionStatus")=="PENDING_BROWSER_REVIEW","Motion cannot be cleared before implementation")
    inventory=load_ref(report.get("inventory"))
    require(inventory.get("source")=="active_crm_read_only" and inventory.get("complete") is True,"Complete active CRM inventory required")
    rows=inventory.get("leads")
    require(isinstance(rows,list) and len(rows)==inventory.get("totalLeads") and len({r.get("slug") for r in rows})==len(rows),"CRM inventory count or duplicate mismatch")
    require(isinstance(inventory.get("observedAt"),str),"Inventory timestamp required")
    stamp=datetime.fromisoformat(inventory["observedAt"].replace("Z","+00:00"))
    require(stamp.tzinfo is not None,"Inventory timestamp must have timezone")
    require(-60<=(datetime.now(timezone.utc)-stamp).total_seconds()<=7*86400,"CRM inventory stale or future-dated")
    expected={}
    for row in rows:
        slug=row.get("slug")
        require(isinstance(slug,str) and bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",slug)),"Invalid CRM lead")
        if slug==run["leadSlug"]:continue
        for field in FIELDS:
            url=row.get(field)
            if not url:continue
            u=urlparse(url)
            require(u.scheme=="https" and bool(u.hostname) and not u.username and not u.password,"Invalid CRM preview URL")
            expected[(slug,url)]=True
    refs=report.get("history")
    require(isinstance(refs,list),"CRM history evidence missing")
    keys=[(r.get("slug"),r.get("url")) for r in refs]
    require(len(set(keys))==len(keys) and set(keys)==set(expected),"History must cover every distinct CRM preview/live URL")
    for r in refs:
        require(r.get("captureStatus")=="verified_actual_site","Unverified or inaccessible CRM site blocks design clearance")
        visual(r.get("desktop"),"desktop");visual(r.get("mobile"),"mobile")
        file_ref(r.get("interactionEvidence"))
    byid={c["id"]:c for c in candidate_artifact.get("candidates",[])}
    candidates=report.get("candidates")
    require(isinstance(candidates,dict) and set(candidates)=={"A","B","C"} and set(byid)==set(candidates),"Three independent visual concepts required")
    reviewer=report.get("reviewerId")
    require(isinstance(reviewer,str) and bool(reviewer.strip()) and reviewer not in {c.get("generatorId") for c in byid.values()},"Independent visual reviewer required")
    require(report.get("baselineMode")=="business_sources_only_no_prior_layout_or_css","Prior layouts must not be generation baselines")
    for cid,c in candidates.items():
        require(visual(c.get("desktop"),"desktop",original_mock=True)==byid[cid]["imageSha256"],"Candidate desktop must match selected mock bytes")
        mobile_sha=visual(c.get("mobile"),"mobile",original_mock=True)
        if byid[cid].get("mobileMock"):
            require(mobile_sha==byid[cid]["mobileMock"]["sha256"],"Candidate mobile must match original mock bytes")
        if phase_aware:
            intent=load_ref(c.get("motionIntent"))
            require(intent.get("status")=="PROPOSED_NOT_EXECUTED" and intent.get("candidateId")==cid,"Candidate-specific motion intent required")
            require(intent.get("desktopSha256")==byid[cid]["imageSha256"] and intent.get("mobileSha256")==mobile_sha,"Motion intent must bind original mock pair")
            require(all(isinstance(intent.get(k),str) and len(intent[k].strip())>=20 for k in ("hero","interactions","reducedMotion")),"Concrete proposed motion behavior required")
        pairs=c.get("historyComparisons")
        require(isinstance(pairs,list) and len(pairs)==len(expected) and {(r.get("slug"),r.get("url")) for r in pairs}==set(expected),"Each candidate must be compared with every CRM site")
        for comparison in pairs:compare(comparison,phase_aware=phase_aware)
    pairs=report.get("candidateComparisons")
    require(isinstance(pairs,list) and len(pairs)==3 and {tuple(x.get("pair",[])) for x in pairs}=={("A","B"),("A","C"),("B","C")},"All three candidate pairs must be compared")
    for pair in pairs:compare(pair,phase_aware=phase_aware)
    return reviewer

def browser_motion_audit(reference, history_reference, selected_id, screenshots, html_sha256):
    """Close the phase-aware motion obligation with actual independently reviewed runtime evidence."""
    history=load_ref(history_reference)
    require(history.get("schemaVersion")==2,"Phase-aware history required")
    report=load_ref(reference)
    require(report.get("schemaVersion")==1 and report.get("historySha256")==history_reference["sha256"],"Browser motion review must bind approved CRM history")
    require(report.get("selectedId")==selected_id and selected_id in history["candidates"],"Browser motion review must bind selected direction")
    require(report.get("status")=="RUNTIME_REVIEWED","Actual runtime motion review required")
    require(report.get("screenshots")==screenshots,"Motion review must bind browser screenshot witnesses")
    require(isinstance(html_sha256,str) and bool(re.fullmatch(r"[a-f0-9]{64}",html_sha256)) and report.get("htmlSha256")==html_sha256,"Motion review must bind approved implementation HTML")
    for viewport in ("desktop","mobile"):
        witness=report.get("viewports",{}).get(viewport,{})
        require(all(witness.get(k) is True for k in ("heroPlaybackObserved","reducedMotionObserved","interactionFeedbackObserved")),"Observed playback, reduced motion and interaction feedback required")
        file_ref(witness.get("runtimeEvidence"))
    expected={(r["slug"],r["url"]) for r in history["history"]}
    comparisons=report.get("historyMotionComparisons")
    require(isinstance(comparisons,list) and len(comparisons)==len(expected) and {(r.get("slug"),r.get("url")) for r in comparisons}==expected,"Runtime motion review must cover every CRM reference")
    for row in comparisons:
        require(row.get("motionLanguage") in ("distinct","similar"),"Unobserved historical motion blocks final clearance")
        require(isinstance(row.get("observations"),str) and len(row["observations"].strip())>=30,"Actual runtime motion observations required")
        file_ref(row.get("historicalMotionEvidence"))
    return report
