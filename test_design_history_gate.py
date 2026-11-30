import copy,hashlib,json,sys,tempfile,unittest
from datetime import datetime,timezone
from pathlib import Path
from test_site_review_rounds import make_png
sys.path.insert(0,str(Path(__file__).parent/"prospector-de-sites/automation"))
import design_history_gate as gate

class DesignHistoryTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup);self.root=Path(tmp.name)
        self.run={"leadSlug":"new-lead","sourceManifestSha256":"a"*64}
        self.inventory={"source":"active_crm_read_only","complete":True,"totalLeads":3,
          "observedAt":datetime.now(timezone.utc).isoformat(),"leads":[
          {"slug":"old-lead","candidate_url":"https://example.org/candidate","live_url":"https://example.org/live"},
          {"slug":"lost-lead","urlNova":"https://example.org/lost","status":"lost"},{"slug":"new-lead"}]}
        self.desktop=self.png("desktop",1440,900);self.mobile=self.png("mobile",390,844)
        witness=self.write("motion.txt","synthetic interaction witness")
        self.keys=[("old-lead","https://example.org/candidate"),("old-lead","https://example.org/live"),("lost-lead","https://example.org/lost")]
        hist=[{"slug":s,"url":u,"captureStatus":"verified_actual_site","desktop":self.desktop,"mobile":self.mobile,"interactionEvidence":witness} for s,u in self.keys]
        self.artifact={"candidates":[]};candidates={}
        for i,c in enumerate("ABC"):
            desktop=self.png(c,1440+i,900)
            self.artifact["candidates"].append({"id":c,"generatorId":"generator-"+c,"imageSha256":desktop["sha256"]})
            candidates[c]={"desktop":desktop,"mobile":self.mobile,"historyComparisons":[{"slug":s,"url":u,**self.comparison()} for s,u in self.keys]}
        self.report={"schemaVersion":1,**self.run,"inventory":self.save("inventory.json",self.inventory),
          "history":hist,"candidates":candidates,"candidateComparisons":[{"pair":list(pair),**self.comparison()} for pair in ("AB","AC","BC")],
          "reviewerId":"independent-judge","baselineMode":"business_sources_only_no_prior_layout_or_css"}
    def comparison(self):
        return {"dimensions":{k:"distinct" for k in gate.DIMENSIONS},"observations":"Synthetic fixture describing substantive structural differences only.","verdict":"DISTINCT"}
    def ref(self,p):
        return {"path":str(p),"sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
    def write(self,name,text):
        p=self.root/name;p.write_text(text,encoding="utf-8");return self.ref(p)
    def save(self,name,obj):return self.write(name,json.dumps(obj))
    def png(self,name,w,h):
        p=self.root/(name+".png");make_png(p,w,h);return self.ref(p)
    def audit(self):
        return gate.audit(self.save("report.json",self.report),self.run,self.artifact)
    def test_complete(self):self.assertEqual(self.audit(),"independent-judge")
    def test_lost_and_unpublished_cannot_be_skipped(self):
        self.report["history"].pop()
        with self.assertRaisesRegex(ValueError,"every distinct"):self.audit()
    def test_two_urls_for_same_lead_required(self):
        self.report["history"].pop(1)
        with self.assertRaisesRegex(ValueError,"every distinct"):self.audit()
    def test_missing_observation(self):
        self.report["candidates"]["A"]["historyComparisons"][0]["dimensions"]["motion_language"]="not_observed"
        with self.assertRaisesRegex(ValueError,"Unobserved"):self.audit()
    def test_cosmetic_changes_only(self):
        x=self.report["candidateComparisons"][0]
        x["dimensions"]={k:"similar" for k in gate.DIMENSIONS}
        x["dimensions"]["palette"]="distinct";x["dimensions"]["typography"]="distinct"
        with self.assertRaisesRegex(ValueError,"Insufficient structural diversity"):self.audit()
    def test_self_review(self):
        self.report["reviewerId"]="generator-A"
        with self.assertRaisesRegex(ValueError,"Independent visual"):self.audit()
    def test_baseline_reuse(self):
        self.report["baselineMode"]="prior-template"
        with self.assertRaisesRegex(ValueError,"generation baselines"):self.audit()
    def test_mock_swap(self):
        self.report["candidates"]["A"]["desktop"]=self.report["candidates"]["B"]["desktop"]
        with self.assertRaisesRegex(ValueError,"mock bytes"):self.audit()
    def test_stale_reference(self):
        Path(self.desktop["path"]).write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError,"missing or changed"):self.audit()
    def test_incomplete_inventory(self):
        self.inventory["totalLeads"]=4;self.report["inventory"]=self.save("inventory.json",self.inventory)
        with self.assertRaisesRegex(ValueError,"inventory count"):self.audit()


    def test_native_mobile_mock_canvas_not_css_viewport(self):
        native=self.png("native-mobile",1024,1536)
        self.assertEqual(gate.visual(native,"mobile",original_mock=True),native["sha256"])
        with self.assertRaisesRegex(ValueError,"Wrong visual evidence viewport"):
            gate.visual(native,"mobile")
        landscape=self.png("wrong-mobile",1536,1024)
        with self.assertRaisesRegex(ValueError,"Wrong visual evidence viewport"):
            gate.visual(landscape,"mobile",original_mock=True)
