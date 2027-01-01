import json
import sys
import tempfile
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import select_fast_ai_zoom as selector
import fast_ai_zoom_native as native


class CanonicalFastStartingPoint(TestCase):
    def test_every_new_fast_pair_and_existing_explicit_legacy(self):
        n={"available":True,"reason":None}
        opts=dict(fps=60,push_frames=51,pull_frames=50,hold_frames=0,wide_zoom=1,peak_zoom=131072)
        with patch.object(selector,"discover",return_value=n), patch.object(selector,"commands",return_value={}):
            result=selector.select(**opts)
            pair=result["recipe_starting_point"]
            self.assertTrue(pair["required_for_new_fast_zoom"])
            self.assertEqual(pair["pan_policy"]["preferred"],"independent-time-quintic-v1")
            self.assertTrue(pair["pan_policy"]["never_silent_legacy"])
            self.assertEqual(selector.select(**opts,generation_profile="raised-cosine-2beat-native-detail-v1")["profile"],"preserve_frozen")
            self.assertEqual(pair["camera_profile"],"raised-cosine-2beat-smooth-pan-v2")
            self.assertEqual(pair["generation_profile"],"raised-cosine-2beat-native-detail-swept-pan-v2")
            self.assertNotIn("recipe_starting_point",selector.select(**opts,generation_profile="legacy-canny"))
            self.assertNotIn("recipe_starting_point",selector.select(**opts,frozen=True))

    def test_intentional_native_default_override_reason_required_and_forwarded(self):
        n={"available":True,"rastermoves":{"python":"actual-python"}}
        request={"parent_input":"actual.png","parent_zoom":1,"parent_bounds":[0,0,1,1],
                 "nominal_size":[432,432],"depth":1,"structure_prompt":"actual",
                 "detail_prompt":"actual","parent_sha256":"a"*64,"model_identity":{"id":"pinned"},
                 "structure_seed":1,"detail_seed":10,"max_disk_bytes":1234,"max_working_bytes":1234,
                 "overrides":{"detail":{"band_gain":1.12}}}
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/"request.json"
            p.write_text(json.dumps(request))
            with self.assertRaisesRegex(ValueError,"recorded project reason"):
                native.native_fast_generation_plan(n,p)
            request["override_reason"]="Reviewed exact candidate requires a lower gain."
            p.write_text(json.dumps(request))
            with patch.object(native,"_json_command",return_value={"geometry_only":True}) as call:
                native.native_fast_generation_plan(n,p)
                argv=call.call_args.args[0]
                self.assertEqual(json.loads(argv[-1])["override_reason"],request["override_reason"])
                self.assertIn("project_override_reason",argv[-2])

    def test_smooth_pan_preflight_request_reuse_is_explicit(self):
        n={"available":True,"framerudiments":{"python":"actual-python"}}
        request={"fields":[],"clock":{},"aspect":1,"reuse_existing":False}
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/"request.json"
            p.write_text(json.dumps(request))
            with patch.object(native,"_json_command",return_value={"geometry_only":True,"render_ready":False}) as call:
                result=native.native_smooth_pan_preflight(n,p)
                self.assertFalse(result["render_ready"])
                self.assertFalse(json.loads(call.call_args.args[0][-1])["reuse_existing"])
            request["reuse_existing"]="yes"
            p.write_text(json.dumps(request))
            with self.assertRaisesRegex(ValueError,"boolean"):
                native.native_smooth_pan_preflight(n,p)
