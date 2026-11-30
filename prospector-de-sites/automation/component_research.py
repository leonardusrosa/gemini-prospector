"""Offline component discovery evidence contract. No provider requests."""
import hashlib,json
from pathlib import Path
from urllib.parse import urlparse

SECTIONS=("hero","navigation","products_menu","gallery","services","testimonials","section_transitions","cta","other")
PROVIDERS={"21st.dev":"21st.dev","reactbits.dev":"reactbits.dev"}

def meaningful(value):
    return isinstance(value,str) and len(value.strip())>=12

def url_ok(url,provider):
    try:
        u=urlparse(url)
        return u.scheme=="https" and not u.username and not u.password and bool(u.hostname) and (u.hostname==provider or u.hostname.endswith("."+provider))
    except (ValueError,TypeError):
        return False

def file_ref(ref,base=None):
    if not isinstance(ref,dict) or not isinstance(ref.get("path"),str):
        raise ValueError("Component research evidence reference required")
    p=Path(ref["path"])
    if base is not None:
        root=Path(base).resolve()
        p=(root/p).resolve()
        if not p.is_relative_to(root):
            raise ValueError("Component evidence must stay within review folder")
    if not p.is_file() or not 0<p.stat().st_size<=8*1024*1024 or hashlib.sha256(p.read_bytes()).hexdigest()!=ref.get("sha256"):
        raise ValueError("Component research evidence missing or changed")
    return p

def validate(report,lead,*,source_hash=None,base=None):
    if not isinstance(report,dict) or report.get("schemaVersion")!=1 or report.get("leadSlug")!=lead:
        raise ValueError("Component research schema/lead mismatch")
    if source_hash is not None and report.get("sourceManifestSha256")!=source_hash:
        raise ValueError("Component research must bind original research manifest")
    sections=report.get("sections")
    if not isinstance(sections,dict) or set(sections)!=set(SECTIONS):
        raise ValueError("Component research must cover all section categories")
    for name,entry in sections.items():
        if not isinstance(entry,dict) or not meaningful(entry.get("rationale")):
            raise ValueError("Section needs a specific research rationale: "+name)
        if entry.get("decision")=="not_applicable":
            if name in ("hero","navigation","section_transitions","cta") or entry.get("searches"):
                raise ValueError("Core sections cannot skip component research")
            continue
        searches=entry.get("searches")
        if not isinstance(searches,dict) or set(searches)!=set(PROVIDERS):
            raise ValueError("Both libraries must be researched: "+name)
        available=[]
        for provider,s in searches.items():
            if not isinstance(s,dict) or not meaningful(s.get("query")) or not url_ok(s.get("url"),provider):
                raise ValueError("Component discovery needs query and provider URL")
            file_ref(s.get("evidence"),base)
            status=s.get("status")
            candidates=s.get("candidates")
            if not isinstance(candidates,list) or len(candidates)>20:
                raise ValueError("Component candidates must be a bounded list")
            if status=="unavailable":
                if candidates or not meaningful(s.get("reason")):
                    raise ValueError("Provider outage needs documented reason")
                continue
            if status not in ("results","no_match") or (status=="results")!=bool(candidates):
                raise ValueError("Search outcome and shortlist mismatch")
            for c in candidates:
                if not isinstance(c,dict) or not isinstance(c.get("name"),str) or not c["name"].strip() or not url_ok(c.get("url"),provider) or not meaningful(c.get("rationale")):
                    raise ValueError("Candidate needs name, source URL and assessment")
                available.append(c["url"])
        decision=entry.get("decision")
        if decision=="adapt":
            if entry.get("selectedUrl") not in available:
                raise ValueError("Adapted component must be shortlisted")
            if entry.get("commercialUse")!="CONFIRMED" or not meaningful(entry.get("license")):
                raise ValueError("Adapted component needs confirmed license")
            file_ref(entry.get("licenseEvidence"),base)
        elif decision=="custom":
            if entry.get("selectedUrl"):
                raise ValueError("Custom decision cannot claim selected external component")
        else:
            raise ValueError("Research requires an explicit adapt/custom decision")
    return {"result":"COMPONENT_RESEARCH_PASS","sections":len(SECTIONS),"productionReleaseAuthorized":False}

def audit_reference(ref,lead,*,source_hash=None,base=None):
    p=file_ref(ref,base)
    return validate(json.loads(p.read_text(encoding="utf-8")),lead,source_hash=source_hash,base=base)
