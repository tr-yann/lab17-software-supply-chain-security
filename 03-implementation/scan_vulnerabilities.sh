#!/bin/bash
# ==============================================================================
# Vulnerability Scanning Script using Anchore Grype
# ==============================================================================

SBOM_FILE="sbom.json"
SEVERITY_THRESHOLD="high"

echo "Starting Vulnerability Scan using SBOM: $SBOM_FILE"

if [ ! -f "$SBOM_FILE" ]; then
    echo "ERROR: SBOM file '$SBOM_FILE' not found. Run generate_sbom.sh first."
    exit 1
fi

echo "Running Grype..."
# Run Grype to scan the SBOM
# The --fail-on flag ensures the pipeline fails if vulnerabilities are found
grype sbom:$SBOM_FILE --fail-on $SEVERITY_THRESHOLD

if [ $? -eq 0 ]; then
    echo "SUCCESS: No $SEVERITY_THRESHOLD severity vulnerabilities found."
else
    echo "FAILED: $SEVERITY_THRESHOLD severity vulnerabilities detected. Blocking deployment."
    exit 1
fi