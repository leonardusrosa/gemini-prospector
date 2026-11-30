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

    def phase_aware(self):
        self.report.update(schemaVersion=2,motionStatus="PENDING_BROWSER_REVIEW")
        for c,entry in self.report["candidates"].items():
            entry["motionIntent"]=self.save("intent-"+c+".json",{
                "candidateId":c,"status":"PROPOSED_NOT_EXECUTED",
                "desktopSha256":entry["desktop"]["sha256"],"mobileSha256":entry["mobile"]["sha256"],
                "hero":"Proposed native one-shot responsive video.",
                "interactions":"Proposed step transitions and selection feedback.",
                "reducedMotion":"Proposed static poster and reduced motion fallback."})
        comparisons=self.report["candidateComparisons"]+[r for c in self.report["candidates"].values() for r in c["historyComparisons"]]
        for r in comparisons:
            r["dimensions"]["motion_language"]="not_observed"
            r.update(verdict="STATIC_DISTINCT_RUNTIME_PENDING",motionBasis="proposed_not_runtime_verified",
                     motionObservation="Synthetic fixture; runtime comparison explicitly deferred.")
        return comparisons

    def test_phase_aware_requires_static_evidence_and_pending_runtime(self):
        comparisons=self.phase_aware()
        self.assertEqual(self.audit(),"independent-judge")
        comparisons[0]["dimensions"]["palette"]="not_observed"
        with self.assertRaisesRegex(ValueError,"Unobserved static"):self.audit()

    def test_phase_aware_no_motion_based_static_score(self):
        comparisons=self.phase_aware()
        c=comparisons[0]
        c["dimensions"]={k:"similar" for k in gate.DIMENSIONS}
        for k in ("palette","layout_geometry","motion_language"):c["dimensions"][k]="distinct"
        with self.assertRaisesRegex(ValueError,"Insufficient structural diversity"):self.audit()

    def test_phase_aware_cannot_claim_runtime_pass(self):
        self.phase_aware()
        self.report["motionStatus"]="RUNTIME_REVIEWED"
        with self.assertRaisesRegex(ValueError,"cannot be cleared"):self.audit()

    def test_phase_aware_requires_hash_bound_motion_intent(self):
        self.phase_aware()
        entry=self.report["candidates"]["A"]
        intent=gate.load_ref(entry["motionIntent"]);intent["desktopSha256"]="b"*64
        entry["motionIntent"]=self.save("wrong-intent.json",intent)
        with self.assertRaisesRegex(ValueError,"bind original"):self.audit()

    def runtime_fixture(self):
        self.phase_aware()
        history=self.save("phase-aware-history.json",self.report)
        shots={"desktop":self.desktop,"mobile":self.mobile}
        witness=self.write("runtime.txt","synthetic observed runtime fixture; not actual site evidence")
        htmlsha="c"*64
        r={"schemaVersion":1,"historySha256":history["sha256"],"selectedId":"C",
           "status":"RUNTIME_REVIEWED","screenshots":shots,"htmlSha256":htmlsha,
           "viewports":{v:{"heroPlaybackObserved":True,"reducedMotionObserved":True,"interactionFeedbackObserved":True,"runtimeEvidence":witness} for v in shots},
           "historyMotionComparisons":[{"slug":s,"url":u,"motionLanguage":"similar","observations":"Synthetic comparison of observed motion behavior.","historicalMotionEvidence":witness} for s,u in self.keys]}
        return history,shots,htmlsha,r

    def test_runtime_review_complete_and_bound(self):
        history,shots,htmlsha,r=self.runtime_fixture()
        def audit():return gate.browser_motion_audit(self.save("runtime.json",r),history,"C",shots,htmlsha)
        self.assertEqual(audit()["status"],"RUNTIME_REVIEWED")
        r["htmlSha256"]="b"*64
        with self.assertRaisesRegex(ValueError,"implementation HTML"):audit()

    def test_runtime_review_blocks_unknown_motion_and_missing_urls(self):
        history,shots,htmlsha,r=self.runtime_fixture()
        def audit():return gate.browser_motion_audit(self.save("runtime.json",r),history,"C",shots,htmlsha)
        r["historyMotionComparisons"][0]["motionLanguage"]="not_observed"
        with self.assertRaisesRegex(ValueError,"Unobserved historical motion"):audit()
        r["historyMotionComparisons"].pop(0)
        with self.assertRaisesRegex(ValueError,"every CRM reference"):audit()

    def test_runtime_review_requires_both_viewports_and_reduced_motion(self):
        history,shots,htmlsha,r=self.runtime_fixture()
        r["viewports"]["mobile"]["reducedMotionObserved"]=False
        with self.assertRaisesRegex(ValueError,"Observed playback"):
            gate.browser_motion_audit(self.save("runtime.json",r),history,"C",shots,htmlsha)
