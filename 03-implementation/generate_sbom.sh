#!/usr/bin/env bash
# Generate and validate a CycloneDX JSON SBOM from an already-built local image.
set -Eeuo pipefail

IMAGE_NAME="${IMAGE_NAME:-cloudshop-app:latest}"
SBOM_FORMAT="${SBOM_FORMAT:-cyclonedx-json}"
SBOM_OUTPUT="${SBOM_OUTPUT:-sbom.json}"
MANIFEST_OUTPUT="${SBOM_OUTPUT}.manifest.json"

if ! command -v docker >/dev/null 2>&1; then
  echo "ERROR: docker is required." >&2
  exit 127
fi
if ! command -v syft >/dev/null 2>&1; then
  echo "ERROR: syft is required. Install Anchore Syft before generating the SBOM." >&2
  exit 127
fi
if ! command -v python3 >/dev/null 2>&1; then
  echo "ERROR: python3 is required to validate the SBOM and create its digest manifest." >&2
  exit 127
fi
if ! docker image inspect "$IMAGE_NAME" >/dev/null 2>&1; then
  echo "ERROR: Docker image '$IMAGE_NAME' not found locally." >&2
  echo "Build the image first, for example: docker build -t \"$IMAGE_NAME\" ." >&2
  exit 1
fi

image_id="$(docker image inspect --format '{{.Id}}' "$IMAGE_NAME")"
output_dir="$(dirname "$SBOM_OUTPUT")"
mkdir -p "$output_dir"
temporary_output="$(mktemp "${SBOM_OUTPUT}.tmp.XXXXXX")"
temporary_manifest="$(mktemp "${MANIFEST_OUTPUT}.tmp.XXXXXX")"
cleanup() {
  rm -f "$temporary_output" "$temporary_manifest"
}
trap cleanup EXIT

echo "Generating $SBOM_FORMAT SBOM for $IMAGE_NAME"
syft "$IMAGE_NAME" -o "$SBOM_FORMAT" > "$temporary_output"
test -s "$temporary_output"
python3 "$(dirname "$0")/verify_sbom.py" \
  --sbom "$temporary_output" \
  --image-ref "$IMAGE_NAME" \
  --image-id "$image_id" \
  --sbom-name "$SBOM_OUTPUT" \
  --manifest "$temporary_manifest"

mv "$temporary_output" "$SBOM_OUTPUT"
mv "$temporary_manifest" "$MANIFEST_OUTPUT"
trap - EXIT

echo "SUCCESS: validated SBOM generated at $SBOM_OUTPUT"
echo "SUCCESS: unsigned digest manifest generated at $MANIFEST_OUTPUT"
