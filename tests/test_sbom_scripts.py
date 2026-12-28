from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
IMPLEMENTATION = ROOT / "03-implementation"


def _fake_command(directory: Path, name: str, body: str) -> None:
    command = directory / name
    command.write_text("#!/bin/sh\n" + body + "\n", encoding="utf-8")
    command.chmod(0o755)


def _environment(bin_dir: Path, **extra: str) -> dict[str, str]:
    env = os.environ.copy()
    env["PATH"] = str(bin_dir) + os.pathsep + env.get("PATH", "")
    env.update(extra)
    return env


def test_sbom_generation_creates_nonempty_file_atomically(tmp_path):
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    _fake_command(bin_dir, "docker", 'if [ "$1" = "image" ] && [ "$2" = "inspect" ]; then if [ "$3" = "--format" ]; then printf "%s\\n" "sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"; fi; exit 0; fi; exit 1')
    _fake_command(bin_dir, "syft", 'printf \'{"bomFormat":"CycloneDX","specVersion":"1.6","version":1,"components":[{"type":"application","name":"fixture"}]}\\n\'')
    output = tmp_path / "artifacts" / "sbom.json"

    result = subprocess.run(
        ["bash", str(IMPLEMENTATION / "generate_sbom.sh")],
        cwd=tmp_path,
        env=_environment(
            bin_dir,
            IMAGE_NAME="fixture:latest",
            SBOM_OUTPUT=str(output),
        ),
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    document = json.loads(output.read_text(encoding="utf-8"))
    assert document["bomFormat"] == "CycloneDX"
    manifest = Path(str(output) + ".manifest.json")
    assert manifest.is_file()
    assert json.loads(manifest.read_text(encoding="utf-8"))["image_id"].startswith("sha256:")
    assert not list(output.parent.glob("*.tmp.*"))


def test_sbom_generation_fails_when_image_is_missing(tmp_path):
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    _fake_command(bin_dir, "docker", "exit 1")
    _fake_command(bin_dir, "syft", "exit 0")

    result = subprocess.run(
        ["bash", str(IMPLEMENTATION / "generate_sbom.sh")],
        cwd=tmp_path,
        env=_environment(bin_dir, IMAGE_NAME="missing:latest"),
        capture_output=True,
        text=True,
    )

    assert result.returncode == 1
    assert "not found locally" in result.stderr


def test_grype_gate_passes_for_clean_scan_and_propagates_findings(tmp_path):
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    _fake_command(bin_dir, "grype", 'exit "${GRYPE_EXIT_CODE:-0}"')
    (tmp_path / "sbom.json").write_text('{"bomFormat":"CycloneDX"}', encoding="utf-8")

    clean = subprocess.run(
        ["bash", str(IMPLEMENTATION / "scan_vulnerabilities.sh")],
        cwd=tmp_path,
        env=_environment(bin_dir),
        capture_output=True,
        text=True,
    )
    assert clean.returncode == 0

    findings = subprocess.run(
        ["bash", str(IMPLEMENTATION / "scan_vulnerabilities.sh")],
        cwd=tmp_path,
        env=_environment(bin_dir, GRYPE_EXIT_CODE="7"),
        capture_output=True,
        text=True,
    )
    assert findings.returncode == 7
    assert "could not complete" in findings.stderr


def test_grype_gate_rejects_missing_sbom(tmp_path):
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    _fake_command(bin_dir, "grype", "exit 0")

    result = subprocess.run(
        ["bash", str(IMPLEMENTATION / "scan_vulnerabilities.sh")],
        cwd=tmp_path,
        env=_environment(bin_dir, SBOM_FILE="missing.json"),
        capture_output=True,
        text=True,
    )

    assert result.returncode == 1
    assert "missing or empty" in result.stderr


def test_sample_image_is_non_root_and_has_a_health_endpoint():
    dockerfile = (IMPLEMENTATION / "Dockerfile").read_text(encoding="utf-8")
    app = (IMPLEMENTATION / "app.py").read_text(encoding="utf-8")
    assert "USER 10001:10001" in dockerfile
    assert "HEALTHCHECK" in dockerfile
    assert '"/health"' in app
