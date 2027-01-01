from pathlib import Path
from unittest import TestCase
from unittest.mock import patch
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import select_fast_ai_zoom as selector


class UnifiedFastRecipe(TestCase):
    def test_named_default_and_explicit_legacy(self):
        n={"available":True,"reason":None,"rastermoves":{"python":"native"}}
        opts=dict(fps=60,push_frames=51,pull_frames=50,hold_frames=0,wide_zoom=1,peak_zoom=131072)
        with patch.object(selector,"discover",return_value=n), patch.object(selector,"commands",return_value={"python_api":{},"generate_layer_after_actual_resource_and_model_admission":["old"]}), patch.object(selector,"native_fast_profile",return_value={"profile":"raised-cosine-2beat-native-detail-swept-pan-v2"}) as profile, patch.object(selector,"native_fast_generation_plan",return_value={"geometry_only":True}) as plan:
            result=selector.select(**opts,native_fast_generation_request="exact.json")
            self.assertEqual(result["generation"]["recipe"],"raised-cosine-2beat-native-detail-swept-pan-v2")
            self.assertTrue(result["generation"]["structure"]["native_full_resolution_tiles"])
            self.assertTrue(result["generation"]["native_profile_available"])
            self.assertFalse(result["render_preflight"]["ready_for_render_preflight"])
            self.assertIn("run_native_tile_batch",result["native_commands"]["python_api"]["generation"])
            plan.assert_called_once_with(n,"exact.json")
            old=selector.select(**opts,generation_profile="legacy-canny")
            self.assertEqual(old["generation"]["structure"]["controlnet_family"],"sd1.5-canny")
            profile.assert_called_once_with(n)
            with self.assertRaises(ValueError):
                selector.select(**opts,generation_profile="legacy-canny",native_fast_generation_request="exact.json")
