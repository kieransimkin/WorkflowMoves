import sys,json,tempfile
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import select_fast_ai_zoom as selector
import fast_ai_zoom_native as native


class BoundedDisplayRoute(TestCase):
    def test_named_default_discovery_and_native_request(self):
        n={"available":True,"reason":None}
        opts=dict(fps=60,push_frames=51,pull_frames=50,hold_frames=0,wide_zoom=1,peak_zoom=131072)
        with patch.object(selector,"discover",return_value=n), patch.object(selector,"commands",return_value={}), patch.object(selector,"native_bounded_display_budget",return_value={"geometry_only":True}) as budget:
            result=selector.select(**opts,native_display_request="actual.json")
            self.assertIn("prepare_bounded_integrated_display",result["display"]["bounded_full_resolution_api"])
            self.assertTrue(result["display"]["bounded_large_field_required"])
            self.assertTrue(result["native_display_budget"]["geometry_only"])
            self.assertFalse(result["render_preflight"]["ready_for_render_preflight"])
            budget.assert_called_once_with(n,"actual.json")
            with self.assertRaises(ValueError):
                selector.select(**opts,native_display_request="actual.json",frozen=True)

    def test_actual_budget_request_forwards_only_expected_fields(self):
        n={"available":True,"framerudiments":{"python":"native"}}
        req={"fields":[],"max_display_bytes":1234,"max_working_bytes":5678,"stripe":32}
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"req.json"
            p.write_text(json.dumps(req))
            with patch.object(native,"_json_command",return_value={"geometry_only":True}) as cmd:
                self.assertTrue(native.native_bounded_display_budget(n,p)["geometry_only"])
                argv=cmd.call_args.args[0]
                self.assertEqual(json.loads(argv[-1]),req)
                self.assertIn("bounded_display_budget",argv[-2])
            p.write_text(json.dumps({**req,"production_accepted":True}))
            with self.assertRaises(ValueError):
                native.native_bounded_display_budget(n,p)
