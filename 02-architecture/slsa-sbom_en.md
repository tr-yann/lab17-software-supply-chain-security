[🇫🇷 Lire en Français](slsa-sbom_fr.md) | 🇬🇧 English Version

# SLSA and SBOM Architecture

## 1. What is an SBOM?
A Software Bill of Materials (SBOM) is like an ingredient list for software. It lists every open-source library, dependency, and version that makes up your application. Without an SBOM, when a new vulnerability is announced (e.g., Log4Shell), you have no idea if you are affected.

## 2. The SLSA Framework
SLSA (Supply-chain Levels for Software Artifacts) is a security framework developed by Google to ensure the integrity of software. It has four levels:
- **SLSA 1:** Documentation of the build process.
- **SLSA 2:** Hosted build service and signed provenance.
- **SLSA 3:** Hardened build platform (prevents tampering).
- **SLSA 4:** Two-party review and hermetic builds.

## 3. The SBOM Generation Workflow
1. **Build:** The developer commits code to GitHub.
2. **Containerize:** The CI/CD pipeline builds a Docker image.
3. **Generate SBOM:** The pipeline runs **Syft** to scan the Docker image and generate an SBOM in SPDX or CycloneDX format.
4. **Scan SBOM:** The pipeline runs **Grype** to compare the SBOM against the National Vulnerability Database (NVD).
5. **Sign:** The SBOM is signed with **Cosign** to prove it hasn't been tampered with.
6. **Store:** The signed SBOM is stored in the artifact repository alongside the container image.
