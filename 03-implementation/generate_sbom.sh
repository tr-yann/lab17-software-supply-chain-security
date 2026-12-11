#!/bin/bash
# ==============================================================================
# SBOM Generation Script using Anchore Syft
# ==============================================================================

# Variables (in a real pipeline, these would be injected by GitHub Actions)
IMAGE_NAME="cloudshop-app:latest"
SBOM_FORMAT="cyclonedx-json"
SBOM_OUTPUT="sbom.json"

echo "Starting SBOM Generation for: $IMAGE_NAME"

# Check if Docker image exists locally
if ! docker image inspect $IMAGE_NAME > /dev/null 2>&1; then
    echo "ERROR: Docker image '$IMAGE_NAME' not found locally."
    echo "Please build the image first (docker build -t $IMAGE_NAME .)."
    exit 1
fi

echo "Running Syft..."
# Run Syft to generate the SBOM (assuming syft is installed)
# In a CI/CD pipeline, you would use the official anchore/syft GitHub Action
syft $IMAGE_NAME -o $SBOM_FORMAT > $SBOM_OUTPUT

if [ $? -eq 0 ]; then
    echo "SUCCESS: SBOM generated at $SBOM_OUTPUT"
else
    echo "ERROR: SBOM generation failed."
    exit 1
fi