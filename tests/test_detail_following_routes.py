import json
import tempfile
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"tools"))
import select_fast_ai_zoom as selection
import fast_ai_zoom_native as native


class TargetRouteTests(TestCase):
    def test_default_route_dispatch_preserves_locked_request(self):
        n={"available":True,"reason":None}
        opts=dict(fps=60,push_frames=120,pull_frames=120,hold_frames=12,wide_zoom=1,peak_zoom=16)
        with patch.object(selection,"discover",return_value=n), patch.object(selection,"commands",return_value={}), patch.object(selection,"native_target_plan",return_value={"read_only":True}) as plan:
            d=selection.select(**opts)
            self.assertEqual(d["target_policy"]["mode"],"detail_following_unless_locked")
            plan.assert_not_called()
            d=selection.select(**opts,target_request="accepted-field.json")
            self.assertEqual(d["target_proposal"],{"read_only":True})
            plan.assert_called_once_with(n,"accepted-field.json")
            with self.assertRaises(ValueError):
                selection.select(**opts,target_request="accepted-field.json",frozen=True)

    def test_actual_dispatch_explicit_request_is_forwarded(self):
        n={"available":True,"framerudiments":{"python":"actual-python"}}
        with tempfile.TemporaryDirectory() as temp:
            request=Path(temp)/"request.json"
            body={"input":"actual.png","input_sha256":"a"*64,"nominal_size":[160,96],
                  "authored_crop":[0,0,160,96],"target_locked":True}
            request.write_text(json.dumps(body))
            with patch.object(native,"_json_command",return_value={"ok":True}) as call:
                self.assertEqual(native.native_target_plan(n,request),{"ok":True})
                argv=call.call_args.args[0]
                self.assertEqual(json.loads(argv[-1]),body)
                self.assertIn("choose_detail_target",argv[-2])
                self.assertIn("actual != r['input_sha256']",argv[-2])
            body["target_locked"]="yes"
            request.write_text(json.dumps(body))
            with self.assertRaisesRegex(ValueError,"boolean"):
                native.native_target_plan(n,request)
