import copy,hashlib,json,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).parent/"prospector-de-sites/automation"))
sys.path.insert(0,str(Path(__file__).parent/"prospector-de-sites"))
import component_research as cr
import site_review_rounds as cycle
from autonomous_site_review_core import check_component_research
from autonomous_site_review_helpers import Review

class ComponentResearchTests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup);self.root=Path(temp.name)
        self.evidence=self.root/"search.txt";self.evidence.write_text("synthetic test fixture only")
        self.ref={"path":str(self.evidence),"sha256":hashlib.sha256(self.evidence.read_bytes()).hexdigest()}
        self.report={"schemaVersion":1,"leadSlug":"fixture","sourceManifestSha256":"a"*64,
          "sections":{section:{"decision":"custom","rationale":"Native interaction preserves accessibility and design.",
           "searches":{provider:{"query":"section interaction pattern "+section,"url":"https://"+provider+"/","status":"results","evidence":dict(self.ref),
            "candidates":[{"name":"Fixture pattern","url":"https://"+provider+"/fixture","rationale":"Considered for this section only."}]} for provider in cr.PROVIDERS}} for section in cr.SECTIONS}}
    def validate(self):
        return cr.validate(self.report,"fixture",source_hash="a"*64)
    def test_valid(self):
        self.assertEqual(self.validate()["result"],"COMPONENT_RESEARCH_PASS")
    def test_missing_provider_or_core_section(self):
        del self.report["sections"]["hero"]["searches"]["reactbits.dev"]
        with self.assertRaisesRegex(ValueError,"Both libraries"):self.validate()
        self.report["sections"]["hero"]={"decision":"not_applicable","rationale":"Trying to skip core section."}
        with self.assertRaisesRegex(ValueError,"Core sections"):self.validate()
    def test_tamper_and_wrong_host(self):
        s=self.report["sections"]["hero"]["searches"]["21st.dev"]
        s["url"]="https://21st.dev.evil.example/"
        with self.assertRaisesRegex(ValueError,"provider URL"):self.validate()
        s["url"]="https://21st.dev/"
        self.evidence.write_text("changed")
        with self.assertRaisesRegex(ValueError,"missing or changed"):self.validate()
    def test_adaptation_requires_license(self):
        section=self.report["sections"]["hero"];section.update(decision="adapt",selectedUrl="https://21st.dev/fixture")
        with self.assertRaisesRegex(ValueError,"confirmed license"):self.validate()
        section.update(commercialUse="CONFIRMED",license="Synthetic example license",licenseEvidence=dict(self.ref))
        self.validate()
        section["selectedUrl"]="https://reactbits.dev/unknown"
        with self.assertRaisesRegex(ValueError,"shortlisted"):self.validate()
    def test_unavailability_requires_witness(self):
        s=self.report["sections"]["hero"]["searches"]["21st.dev"];s.update(status="unavailable",candidates=[])
        with self.assertRaisesRegex(ValueError,"documented reason"):self.validate()
        s["reason"]="Synthetic provider unavailable in fixture";self.validate()
    def test_new_stage_fails_before_design_without_report(self):
        artifact={"schemaVersion":1,"stage":"INDEPENDENT_DESIGN_DIRECTION","sourceManifestSha256":"a"*64}
        current={"schemaVersion":4,"leadSlug":"fixture","sourceManifestSha256":"a"*64}
        with self.assertRaisesRegex(ValueError,"evidence reference"):cycle._stage_content_checks("INDEPENDENT_DESIGN_DIRECTION",artifact,current)
    def test_static_gate_requires_policy_for_regeneration(self):
        r=Review();check_component_research({"slug":"fixture","activeRegeneration":True},"",r,self.root)
        self.assertTrue(any("Component research policy" in str(x) for x in vars(r).values()))
    def test_source_binding(self):
        with self.assertRaisesRegex(ValueError,"original research manifest"):
            cr.validate(self.report,"fixture",source_hash="b"*64)
