#!/usr/bin/env bash
# Scan a generated CycloneDX SBOM with Anchore Grype.
set -Eeuo pipefail

SBOM_FILE="${SBOM_FILE:-sbom.json}"
SEVERITY_THRESHOLD="${SEVERITY_THRESHOLD:-high}"

if ! command -v grype >/dev/null 2>&1; then
    echo "ERROR: grype is required. Install Anchore Grype first." >&2
    exit 127
fi
if [[ ! -s "$SBOM_FILE" ]]; then
    echo "ERROR: SBOM file '$SBOM_FILE' is missing or empty. Run generate_sbom.sh first." >&2
    exit 1
fi
case "$SEVERITY_THRESHOLD" in
    negligible|low|medium|high|critical) ;;
    *)
        echo "ERROR: unsupported severity threshold '$SEVERITY_THRESHOLD'." >&2
        exit 2
        ;;
esac

echo "Starting vulnerability scan: $SBOM_FILE (blocking at $SEVERITY_THRESHOLD)"
if grype "sbom:$SBOM_FILE" --fail-on "$SEVERITY_THRESHOLD"; then
    echo "SUCCESS: no vulnerabilities at or above $SEVERITY_THRESHOLD."
else
    status=$?
    echo "FAILED: Grype reported vulnerabilities or could not complete (exit $status)." >&2
    exit "$status"
fi
