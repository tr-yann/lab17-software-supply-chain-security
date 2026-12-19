[Lire en Français](sbom-lifecycle-and-supply-chain-controls_fr.md) | English Version

# SBOM Lifecycle and Software Supply Chain Controls

> **Target-state guidance:** The controls below describe a possible organisational workflow. They are not all implemented by this repository. The current lab demonstrates a local container-image build, SBOM generation with Syft and vulnerability scanning with Grype through the documented scripts. It does not currently implement signed SBOM publication, SLSA provenance generation or verification, Cosign image signing, central SBOM inventory, or production CI/CD enforcement.

## 1. SBOM generation
- Generate an SBOM at build time in a supported CycloneDX or SPDX format.
- Define whether the SBOM covers direct and transitive dependencies, operating-system packages, build dependencies and container base images.
- Record the source revision, build identity, artefact digest, tool versions and generation time.
- Treat an SBOM as an inventory snapshot, not proof that components are secure, complete or exploitable.

## 2. SBOM distribution and ingestion
- Publish SBOMs only through an approved artefact repository or customer channel, with access controls and integrity protection.
- Ingest supplier SBOMs into an inventory after validating format, provenance, scope and freshness.
- Track SBOM coverage and known gaps by application, release and supplier.

## 3. Vulnerability and exploitability management
- Scan SBOMs with Grype, Trivy or an equivalent tool, using recorded database versions and scan timestamps.
- Use VEX where supported to communicate exploitability status and the evidence behind not-affected or affected statements.
- Correlate CVE, CVSS, EPSS, reachability, exposure, asset criticality and available mitigations; do not use a single score as the complete prioritisation method.
- Define remediation objectives according to severity, exposure, exploitability, business impact and applicable obligations. Record exceptions and risk owners.

## 4. Supply chain assurance controls
- Pin dependencies and maintain lockfiles where supported by the ecosystem.
- Use approved package sources and controls against dependency confusion and typosquatting.
- Apply branch protection, peer review and appropriate commit or release-signing controls.
- Where implemented, generate and verify SLSA provenance; do not claim a SLSA level without evidence that the corresponding requirements are met.
- Scan source code, dependencies, containers and secrets in the actual CI workflow.
- Where implemented, sign artefacts and verify signatures before deployment.
- Restrict CI/CD runner permissions, isolate workloads and protect secrets.

## 5. Vendor and third-party requirements
- Define SBOM and vulnerability-disclosure requirements proportionately for critical suppliers and product types.
- Assess supplier attestations and security evidence for scope, date, independence and limitations.
- Track material subcontractors, open-source components and end-of-support dependencies.
- Define contractual incident notification, cooperation, remediation and exit requirements.

## 6. Incident response for a compromised dependency
- Identify affected applications and releases from the available component inventory.
- Validate whether the vulnerable component is present, reachable and exposed before selecting containment.
- Deploy a vendor-supported fix or proportionate mitigation through controlled change management.
- Assess customer, contractual and regulatory notifications for each affected entity and service.
- Update the SBOM, VEX record, vulnerability register and incident evidence.

