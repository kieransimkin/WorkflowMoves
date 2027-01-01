import sys
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import select_fast_ai_zoom as selection

class NativeBeatRecipeRoute(TestCase):
    def test_native_clock_default_and_authored_explicit(self):
        native={"available":True,"reason":None}
        clock={"fps":60.0,"first_frame":0,"apex_frame":51,"hold_end_frame":51,
               "last_frame":101,"recipe_profile":"raised-cosine-2beat-smooth-pan-v2"}
        opts={"fps":60,"wide_zoom":1,"peak_zoom":131072,"pull_frames":None,"hold_frames":None,"bpm":142}
        with patch.object(selection,"native_beat_clock",return_value=clock) as resolve, patch.object(selection,"discover",return_value=native), patch.object(selection,"commands",return_value={}):
            result=selection.select(**opts,push_frames=None)
            self.assertEqual(result["camera_recipe"],clock)
            self.assertEqual(result["camera"]["push_frames"],51)
            self.assertEqual(result["camera"]["pull_frames"],50)
            self.assertEqual(result["camera"]["hold_frames"],0)
            resolve.assert_called_once_with(None,60,142)
            old=selection.select(**{**opts,"pull_frames":120,"hold_frames":12},push_frames=120)
            self.assertNotIn("camera_recipe",old)
            self.assertEqual(old["camera"]["push_frames"],120)
            resolve.assert_called_once()
            with self.assertRaises(ValueError):
                selection.select(**opts,push_frames=None,frozen=True)
