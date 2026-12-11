[🇫🇷 Lire en Français](supply-chain-policy_fr.md) | 🇬🇧 English Version

# Software Supply Chain Security Policy

## 1. Purpose
This policy defines the security requirements for acquiring, building, and deploying software components. It mitigates the risk of supply chain attacks (e.g., SolarWinds, Log4j).

## 2. Developer Requirements
- **No Direct Downloads:** Developers are prohibited from downloading libraries directly from the internet on their local machines.
- **Approved Repository:** All third-party libraries must be pulled from the company's internal, vetted artifact repository (e.g., Nexus, Artifactory).
- **Dependency Pinning:** Developers must specify exact versions in their configuration files (e.g., `requirements.txt`, `pom.xml`). Using wildcard versions (`*` or `latest`) is strictly forbidden.

## 3. CI/CD Pipeline Requirements
- **SBOM Generation:** Every build must generate a Software Bill of Materials using Syft.
- **Vulnerability Scanning:** Every build must be scanned using Grype. If a CRITICAL vulnerability is found, the build must fail.
- **Artifact Signing:** Every container image must be signed using Cosign (SLSA Level 2).

## 4. Vendor Requirements
- All software vendors must provide a valid SBOM in CycloneDX or SPDX format before their software can be deployed in the company environment.
