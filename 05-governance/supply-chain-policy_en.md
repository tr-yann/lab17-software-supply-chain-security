[Lire en Français](supply-chain-policy_fr.md) | English Version

# Software Supply Chain Security Policy

## 1. Purpose
This policy defines risk-based requirements for acquiring, building, signing and deploying software components. It aims to reduce exposure to compromised dependencies, malicious packages, vulnerable components and untrusted build processes.

## 2. Developer Requirements
- **Approved Sources:** Obtain dependencies from approved package registries or the organisation's vetted artifact repository. Direct downloads require an approved exception and must be recorded.
- **Dependency Pinning:** Pin versions and use lockfiles or equivalent reproducible dependency controls where supported. Verify package integrity and publisher identity where available.
- **Review:** Review new dependencies for provenance, maintenance status, licence, vulnerability exposure and business necessity.

## 3. CI/CD Pipeline Requirements
- **SBOM:** Generate an SBOM for each defined release artefact, documenting its scope and known coverage limitations.
- **Vulnerability Scanning:** Scan dependencies and images using approved tools. Critical findings block release unless a time-limited, documented exception is approved by the authorised risk owner.
- **Provenance:** Generate and verify build provenance using the hosted build platform. State the SLSA version and level actually achieved.
- **Artifact Signing:** Sign release artefacts and attach verifiable provenance/SBOM attestations where supported. Signing alone does not establish SLSA compliance.

## 4. Supplier Requirements
- Require an SBOM, component inventory or equivalent dependency transparency for suppliers and products where proportionate to risk and technically available.
- For high-risk or critical software, define SBOM format, scope, update frequency, vulnerability notification, provenance evidence, audit rights and remediation expectations contractually.
- Record approved exceptions where a supplier cannot provide the requested artefacts; assess compensating controls and review the exception periodically.

## 5. Governance and Exceptions
Assign an owner to each material software supply-chain risk. Maintain evidence of dependency reviews, scans, signatures, provenance verification, exceptions and remediation. Review the policy at least annually and after material supply-chain incidents.
