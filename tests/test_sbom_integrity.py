from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
IMPLEMENTATION = ROOT / "03-implementation"
sys.path.insert(0, str(IMPLEMENTATION))
from verify_sbom import create_manifest, validate_sbom_document


IMAGE_ID = "sha256:" + "a" * 64
VALID_SBOM = {
    "bomFormat": "CycloneDX",
    "specVersion": "1.6",
    "version": 1,
    "serialNumber": "urn:uuid:12345678-1234-1234-1234-123456789abc",
    "metadata": {"component": {"type": "application", "name": "sample", "bom-ref": "app"}},
    "components": [
        {"type": "library", "name": "requests", "version": "2.32.0", "bom-ref": "pkg-1",
         "purl": "pkg:pypi/requests@2.32.0",
         "hashes": [{"alg": "SHA-256", "content": "b" * 64}]}
    ],
    "dependencies": [{"ref": "app", "dependsOn": ["pkg-1"]}, {"ref": "pkg-1", "dependsOn": []}],
}


def test_validates_cyclonedx_and_dependency_references():
    assert validate_sbom_document(VALID_SBOM) == []


def test_rejects_duplicate_component_references():
    document = {**VALID_SBOM, "components": [
        VALID_SBOM["components"][0], {**VALID_SBOM["components"][0], "name": "duplicate"}
    ]}
    assert any("Duplicate bom-ref" in error for error in validate_sbom_document(document))


def test_rejects_invalid_component_hash():
    document = {**VALID_SBOM, "components": [
        {**VALID_SBOM["components"][0], "hashes": [{"alg": "SHA-256", "content": "bad"}]}
    ]}
    assert any("invalid SHA-256 digest" in error for error in validate_sbom_document(document))


def test_rejects_unresolved_dependency_reference():
    document = {**VALID_SBOM, "dependencies": [{"ref": "missing", "dependsOn": []}]}
    assert any("does not resolve" in error for error in validate_sbom_document(document))


def test_manifest_binds_sbom_digest_to_image_id(tmp_path):
    sbom = tmp_path / "sbom.json"
    sbom.write_text(json.dumps(VALID_SBOM), encoding="utf-8")
    manifest = create_manifest(sbom, "sample:latest", IMAGE_ID, "sbom.json")
    assert manifest["sbom_sha256"] == hashlib.sha256(sbom.read_bytes()).hexdigest()
    assert manifest["image_id"] == IMAGE_ID
    assert manifest["signature_status"] == "UNSIGNED"


def test_manifest_rejects_non_digest_image_id(tmp_path):
    sbom = tmp_path / "sbom.json"
    sbom.write_text(json.dumps(VALID_SBOM), encoding="utf-8")
    with pytest.raises(ValueError, match="Docker sha256 image ID"):
        create_manifest(sbom, "sample:latest", "latest", "sbom.json")


def _fake_command(directory: Path, name: str, body: str) -> None:
    command = directory / name
    command.write_text("#!/bin/sh\n" + body + "\n", encoding="utf-8")
    command.chmod(0o755)


def _environment(bin_dir: Path, **extra: str) -> dict[str, str]:
    env = os.environ.copy()
    env["PATH"] = str(bin_dir) + os.pathsep + env.get("PATH", "")
    env.update(extra)
    return env


def test_sbom_generation_creates_validated_sbom_and_image_manifest_atomically(tmp_path):
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    _fake_command(bin_dir, "docker", 'if [ "$1" = "image" ] && [ "$2" = "inspect" ]; then if [ "$3" = "--format" ]; then printf "%s\\n" "' + IMAGE_ID + '"; fi; exit 0; fi; exit 1')
    valid = json.dumps(VALID_SBOM)
    _fake_command(bin_dir, "syft", "cat <<'JSON'\n" + valid + "\nJSON")
    output = tmp_path / "artifacts" / "sbom.json"
    result = subprocess.run(
        ["bash", str(IMPLEMENTATION / "generate_sbom.sh")],
        cwd=tmp_path,
        env=_environment(bin_dir, IMAGE_NAME="fixture:latest", SBOM_OUTPUT=str(output)),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    manifest = json.loads(Path(str(output) + ".manifest.json").read_text(encoding="utf-8"))
    assert manifest["image_id"] == IMAGE_ID
    assert manifest["sbom_sha256"] == hashlib.sha256(output.read_bytes()).hexdigest()
    assert manifest["sbom_file"] == str(output)


def test_sbom_generation_does_not_replace_existing_output_when_invalid(tmp_path):
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    _fake_command(bin_dir, "docker", 'if [ "$1" = "image" ] && [ "$2" = "inspect" ]; then if [ "$3" = "--format" ]; then printf "%s\\n" "' + IMAGE_ID + '"; fi; exit 0; fi; exit 1')
    _fake_command(bin_dir, "syft", "printf '{\"bomFormat\":\"invalid\"}\\n'")
    output = tmp_path / "sbom.json"
    output.write_text("previous-valid-artifact", encoding="utf-8")
    result = subprocess.run(
        ["bash", str(IMPLEMENTATION / "generate_sbom.sh")],
        cwd=tmp_path,
        env=_environment(bin_dir, IMAGE_NAME="fixture:latest", SBOM_OUTPUT=str(output)),
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
    assert output.read_text(encoding="utf-8") == "previous-valid-artifact"
    assert not list(tmp_path.glob("*.tmp.*"))
