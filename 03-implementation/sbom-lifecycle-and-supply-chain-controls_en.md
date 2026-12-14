[🇫🇷 Lire en Français](sbom-lifecycle-and-supply-chain-controls_fr.md) | 🇬🇧 English Version

# SBOM Lifecycle and Supply Chain Controls

## 1. SBOM generation
- Generate SBOM at build time in CycloneDX or SPDX format.
- Include direct and transitive dependencies, versions, licenses and hashes.
- Generate for container images and application packages.
- Sign the SBOM and store it with the build artifact.

## 2. SBOM distribution and ingestion
- Publish SBOM to the artifact repository or customer portal.
- Ingest supplier SBOMs and store them in a central inventory.
- Track SBOM coverage by application and supplier.

## 3. Vulnerability and exploitability management
- Scan SBOM with Grype, Trivy or equivalent.
- Use VEX to record exploitability status and not affected statements.
- Track CVEs, CVSS, EPSS and asset criticality.
- Define remediation SLAs by severity and exposure.

## 4. Supply chain controls
- Pin dependencies and commit lockfiles.
- Use allowlists for approved packages and registries.
- Enforce branch protection, peer review and signed commits.
- Generate SLSA provenance and verify provenance at deployment.
- Scan source code, dependencies, containers and secrets in CI.
- Sign container images and verify signatures before deployment.
- Control CI/CD runner permissions and secrets.

## 5. Vendor and third-party requirements
- Require SBOM from critical software suppliers.
- Review supplier security questionnaires and attestations.
- Track subcontractors and open-source components.
- Define notification obligations for compromised dependencies.

## 6. Incident response for a compromised dependency
- Identify affected applications from the SBOM inventory.
- Block vulnerable versions and deploy patched or mitigated builds.
- Notify customers and regulators when required.
- Update SBOM, VEX and vulnerability register.
