#!/usr/bin/env bash
# Generate a CycloneDX JSON SBOM from an already-built local container image.
set -Eeuo pipefail

IMAGE_NAME="${IMAGE_NAME:-cloudshop-app:latest}"
SBOM_FORMAT="${SBOM_FORMAT:-cyclonedx-json}"
SBOM_OUTPUT="${SBOM_OUTPUT:-sbom.json}"

if ! command -v docker >/dev/null 2>&1; then
  echo "ERROR: docker is required." >&2
  exit 127
fi
if ! command -v syft >/dev/null 2>&1; then
  echo "ERROR: syft is required. Install Anchore Syft before generating the SBOM." >&2
  exit 127
fi
if ! docker image inspect "$IMAGE_NAME" >/dev/null 2>&1; then
  echo "ERROR: Docker image '$IMAGE_NAME' not found locally." >&2
  echo "Build the image first, for example: docker build -t \"$IMAGE_NAME\" ." >&2
  exit 1
fi

output_dir="$(dirname "$SBOM_OUTPUT")"
mkdir -p "$output_dir"
temporary_output="$(mktemp "${SBOM_OUTPUT}.tmp.XXXXXX")"
cleanup() {
  rm -f "$temporary_output"
}
trap cleanup EXIT

echo "Generating $SBOM_FORMAT SBOM for $IMAGE_NAME"
syft "$IMAGE_NAME" -o "$SBOM_FORMAT" > "$temporary_output"
test -s "$temporary_output"
mv "$temporary_output" "$SBOM_OUTPUT"
trap - EXIT

echo "SUCCESS: SBOM generated at $SBOM_OUTPUT"
