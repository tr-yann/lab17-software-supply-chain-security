"""Validate CycloneDX SBOM structure and write an image-bound digest manifest.

The manifest is unsigned integrity metadata, not a cryptographic signature or
trusted build attestation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

DIGEST_LENGTHS = {"MD5": 32, "SHA-1": 40, "SHA-256": 64, "SHA-384": 96, "SHA-512": 128}


def validate_sbom_document(document: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(document, dict):
        return ["SBOM root must be a JSON object."]
    if document.get("bomFormat") != "CycloneDX":
        errors.append("bomFormat must be CycloneDX.")
    if not isinstance(document.get("specVersion"), str) or document.get("specVersion") not in {"1.4", "1.5", "1.6"}:
        errors.append("specVersion must be one of 1.4, 1.5 or 1.6.")
    version = document.get("version")
    if isinstance(version, bool) or not isinstance(version, int) or version < 1:
        errors.append("version must be a positive integer.")
    serial = document.get("serialNumber")
    if serial is not None and (not isinstance(serial, str) or not re.fullmatch(r"urn:uuid:[0-9a-fA-F-]{36}", serial)):
        errors.append("serialNumber, when present, must be a UUID URN.")

    components = document.get("components")
    if not isinstance(components, list) or not components:
        errors.append("components must be a non-empty list.")
        components = []
    references: set[str] = set()
    for index, component in enumerate(components):
        if not isinstance(component, dict):
            errors.append(f"components[{index}] must be an object.")
            continue
        if not isinstance(component.get("type"), str) or not component["type"].strip():
            errors.append(f"components[{index}].type is required.")
        if not isinstance(component.get("name"), str) or not component["name"].strip():
            errors.append(f"components[{index}].name is required.")
        bom_ref = component.get("bom-ref")
        if bom_ref is not None:
            if not isinstance(bom_ref, str) or not bom_ref.strip():
                errors.append(f"components[{index}].bom-ref must be a non-empty string.")
            elif bom_ref in references:
                errors.append(f"Duplicate bom-ref: {bom_ref}.")
            else:
                references.add(bom_ref)
        purl = component.get("purl")
        if purl is not None and (not isinstance(purl, str) or not purl.startswith("pkg:")):
            errors.append(f"components[{index}].purl must use the package URL scheme.")
        hashes = component.get("hashes", [])
        if not isinstance(hashes, list):
            errors.append(f"components[{index}].hashes must be a list.")
            continue
        for hash_index, item in enumerate(hashes):
            if not isinstance(item, dict):
                errors.append(f"components[{index}].hashes[{hash_index}] must be an object.")
                continue
            algorithm, content = item.get("alg"), item.get("content")
            if not isinstance(algorithm, str) or algorithm not in DIGEST_LENGTHS:
                errors.append(f"components[{index}].hashes[{hash_index}] uses unsupported algorithm.")
                continue
            if not isinstance(content, str) or not re.fullmatch(r"[A-Fa-f0-9]+", content) or len(content) != DIGEST_LENGTHS[algorithm]:
                errors.append(f"components[{index}].hashes[{hash_index}] has invalid {algorithm} digest.")

    metadata = document.get("metadata", {})
    if metadata is not None and not isinstance(metadata, dict):
        errors.append("metadata must be an object when present.")
    elif isinstance(metadata, dict):
        root_component = metadata.get("component")
        if root_component is not None:
            if not isinstance(root_component, dict):
                errors.append("metadata.component must be an object.")
            elif isinstance(root_component.get("bom-ref"), str):
                if root_component["bom-ref"] in references:
                    errors.append(f"Duplicate bom-ref: {root_component['bom-ref']}.")
                references.add(root_component["bom-ref"])

    dependencies = document.get("dependencies", [])
    if not isinstance(dependencies, list):
        errors.append("dependencies must be a list.")
    else:
        for index, dependency in enumerate(dependencies):
            if not isinstance(dependency, dict):
                errors.append(f"dependencies[{index}] must be an object.")
                continue
            ref = dependency.get("ref")
            depends_on = dependency.get("dependsOn", [])
            if not isinstance(ref, str) or ref not in references:
                errors.append(f"dependencies[{index}].ref does not resolve to a declared bom-ref.")
            if not isinstance(depends_on, list):
                errors.append(f"dependencies[{index}].dependsOn must be a list.")
            else:
                for target in depends_on:
                    if not isinstance(target, str) or target not in references:
                        errors.append(f"dependencies[{index}] contains an unresolved dependency reference.")
    return errors


def create_manifest(sbom_path: Path, image_ref: str, image_id: str, sbom_name: str) -> dict[str, Any]:
    if not re.fullmatch(r"sha256:[a-f0-9]{64}", image_id):
        raise ValueError("image_id must be a Docker sha256 image ID.")
    document = json.loads(sbom_path.read_text(encoding="utf-8"))
    errors = validate_sbom_document(document)
    if errors:
        raise ValueError("Invalid CycloneDX SBOM: " + "; ".join(errors))
    digest = hashlib.sha256(sbom_path.read_bytes()).hexdigest()
    return {
        "manifest_schema": "lab17-sbom-integrity-manifest-v1",
        "image_reference": image_ref,
        "image_id": image_id,
        "sbom_file": sbom_name,
        "sbom_sha256": digest,
        "generated_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "signature_status": "UNSIGNED",
        "assurance_note": "Digest linkage only; this manifest is not a signature or trusted build attestation.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sbom", required=True, type=Path)
    parser.add_argument("--image-ref", required=True)
    parser.add_argument("--image-id", required=True)
    parser.add_argument("--sbom-name", required=True)
    parser.add_argument("--manifest", required=True, type=Path)
    args = parser.parse_args()
    try:
        manifest = create_manifest(args.sbom, args.image_ref, args.image_id, args.sbom_name)
        args.manifest.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"SUCCESS: CycloneDX SBOM validated; digest manifest written to {args.manifest}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
