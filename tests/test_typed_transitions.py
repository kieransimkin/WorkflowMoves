import unittest
from pathlib import Path

class TypedTransitions(unittest.TestCase):
    def test_transition_policy_in_authoring_and_review(self):
        root = Path(__file__).resolve().parents[1]
        for rel in ("workflows/animated-storyboards.md", "workflows/lyric-video-storyboarding.md",
                    "workflows/rendered-video-verification.md", "skills/storyboard-lyric-videos/SKILL.md",
                    "skills/storyboard-lyric-videos/assets/storyboard-template.md"):
            text = (root / rel).read_text(encoding="utf-8")
            self.assertIn("Give every boundary a transition type", text)
            self.assertIn("No hard cuts unless specifically designed in the storyboard", text)
            self.assertIn("applies only to rendered sprite skeleton characters", text)
            self.assertNotIn("Use a full-width cut for ordinary profile reversals", text)
