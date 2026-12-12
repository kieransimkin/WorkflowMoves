#!/usr/bin/env python3
"""Forward-test the EPK effect harness scaffolder and validator in a temporary directory."""

from __future__ import annotations

import json
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def run(command: list[str], expected: int) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(command, text=True, capture_output=True, encoding="utf-8")
    if result.returncode != expected:
        raise AssertionError(
            f"Expected exit {expected}, got {result.returncode}\nCOMMAND: {command}\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"
        )
    return result


def main() -> int:
    scripts = Path(__file__).resolve().parent
    scaffold = scripts / "new_effect_harness.py"
    validator = scripts / "validate_effect_harness.py"
    with tempfile.TemporaryDirectory(prefix="epk-effect-harness-") as temporary:
        output = Path(temporary) / "qa"
        command = [
            sys.executable,
            str(scaffold),
            "--effect-slug", "forward-test",
            "--title", "Forward Test",
            "--page-id", "1001",
            "--root-selector", "[data-forward-test]",
            "--output-root", str(output),
            "--bpm", "116",
            "--input-mode", "pointer",
            "--input-mode", "keyboard",
        ]
        run(command, 0)
        harness = output / "forward-test"
        required = {
            "effect-harness.manifest.json", "effect-harness.schema.json", "effect-harness-results.schema.json", "live-lab.html", "candidate.html",
            "harness.css", "harness-runtime.js", "harness-probe.js", "harness-bridge.js", "effect-under-test-adapter.js",
        }
        missing = sorted(name for name in required if not (harness / name).is_file())
        if missing:
            raise AssertionError(f"Scaffold is missing: {missing}")
        manifest = json.loads((harness / "effect-harness.manifest.json").read_text(encoding="utf-8"))
        assert manifest["effect"]["slug"] == "forward-test"
        assert manifest["effect"]["pageId"] == 1001
        assert manifest["effect"]["inputModes"] == ["pointer", "keyboard"]
        assert manifest["release"]["bpm"] == 116
        assert {item["group"] for item in manifest["parameters"]} == {"master", "timing", "effect"}

        scaffold_result = run([sys.executable, str(validator), str(harness), "--mode", "scaffold"], 0)
        scaffold_report = json.loads(scaffold_result.stdout)
        assert scaffold_report["status"] == "PASS"
        assert any(item["code"] == "INTEGRATION_PENDING" for item in scaffold_report["findings"])

        risky_css = harness / "risky.css"
        risky_css.write_text("@keyframes bad { from { background-position: 0 0; } to { background-position: 100% 0; } }\n", encoding="utf-8")
        original_manifest = json.loads((harness / "effect-harness.manifest.json").read_text(encoding="utf-8"))
        risky_manifest = json.loads(json.dumps(original_manifest))
        risky_manifest["effect"]["productionCss"] = ["risky.css"]
        risky_manifest["effect"]["productionHashes"] = {
            "risky.css": hashlib.sha256(risky_css.read_bytes()).hexdigest().upper()
        }
        (harness / "effect-harness.manifest.json").write_text(json.dumps(risky_manifest, indent=2) + "\n", encoding="utf-8")
        risk_result = run([sys.executable, str(validator), str(harness), "--mode", "scaffold"], 1)
        risk_report = json.loads(risk_result.stdout)
        assert any(item["code"] == "CSS_CONTINUOUS_RISK" for item in risk_report["findings"])
        risky_css.unlink()
        (harness / "effect-harness.manifest.json").write_text(json.dumps(original_manifest, indent=2) + "\n", encoding="utf-8")

        prelive_result = run([sys.executable, str(validator), str(harness), "--mode", "prelive"], 1)
        prelive_report = json.loads(prelive_result.stdout)
        assert prelive_report["status"] == "FAIL"
        assert any(item["code"] == "EVIDENCE" for item in prelive_report["findings"])
        assert any(item["code"] == "BPM_EVIDENCE" for item in prelive_report["findings"])

        overwrite = run(command, 1)
        assert "Refusing to overwrite" in overwrite.stderr

        node = shutil.which("node")
        if node:
            for path in harness.glob("*.js"):
                run([node, "--check", str(path)], 0)

    print("EPK effect harness workflow forward-test passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
