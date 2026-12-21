[Lire en Français](retrospective_fr.md) | English Version

# Retrospective: Lab 17

## What Worked Well
- **The Power of the SBOM:** Generating the SBOM (Software Bill of Materials) is a game-changer. It transforms a chaotic environment into a queryable database. When a new vulnerability advisory is published, an up-to-date SBOM can help identify potentially affected components and versions. Results still require validation against product usage, dependency reachability, exploitability and remediation status.
- **Shift-left security:** Integrating Syft and Grype can improve component visibility and identify known vulnerabilities in scanned artefacts. It does not prevent all vulnerable code from reaching production; release blocking, provenance and integrity claims must match the exact controls and artefacts tested.

## What I Would Do Differently
- **Automated Remediation:** I would add a Dependabot configuration to automatically create Pull Requests when a library is outdated or vulnerable.
- **Vendor SBOM Ingestion:** I would build a pipeline to automatically ingest and scan the SBOMs provided by third-party vendors (like Salesforce or Microsoft), not just our internal code.

## Residual Risks
- **The Zero-Day Problem:** SBOMs only protect you against *known* vulnerabilities. If a zero-day is discovered in a library, the SBOM won't help until the CVE is published.
- **SBOM Sprawl:** If the company builds 1,000 applications, storing and querying 1,000 SBOMs requires a solid data platform. We would need a dedicated SBOM management tool.

## Evidence and interpretation note

An SBOM improves component visibility but does not prevent vulnerable code from reaching production, identify every vulnerability or establish software integrity by itself. Claims about release blocking, provenance, signing and verification must be limited to the exact CI steps and artefacts tested.
