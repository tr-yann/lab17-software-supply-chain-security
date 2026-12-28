[Lire en Français](incident-playbook_fr.md) | English Version

# Software Supply Chain Incident Response Playbook

## 1. Scenario
A CERT or trusted supplier reports a critical vulnerability in a widely used open-source dependency, and exploitation may be occurring. The scenario below is fictional. Product names, versions, affected applications and timelines must be replaced with verified incident facts.

## 2. Phase 1: Discovery and scoping
1. **Validate the advisory:** Confirm the affected package, version range, vulnerable functionality, fixed versions and exploit status using vendor advisories and authoritative vulnerability records.
2. **Query the SBOM inventory:** Identify products and builds containing the affected component, including transitive dependencies and container base images where covered.
3. **Confirm exposure:** Determine whether the vulnerable code is present, reachable, enabled and exposed in each affected service. Distinguish inventory matches from confirmed exploitability or compromise.
4. **Preserve evidence:** Retain the advisory, SBOM version, build digest, package metadata, scan database version and timestamps.

## 3. Phase 2: Containment
1. Apply proportionate controls such as WAF rules, feature disablement, network restrictions or temporary service isolation where technically appropriate.
2. Validate that compensating controls do not create unacceptable availability, safety or data-integrity risks.
3. Increase monitoring for relevant indicators and preserve logs. Do not assume that a WAF rule fully mitigates the vulnerability.
4. Notify service owners, incident command, Legal/Compliance and relevant suppliers according to the incident process.

## 4. Phase 3: Remediation and verification
1. Upgrade to a vendor-supported fixed version or apply the vendor's recommended mitigation. Do not select a version solely because it is newer.
2. Rebuild affected artefacts from trusted source and build environments. Generate a new SBOM and provenance record.
3. Run tests, dependency scans and image scans against the new immutable artefact digest.
4. Verify deployment, monitor for recurrence and retain the change approval, scan results and deployment evidence.
5. Where immediate remediation is not possible, document the risk owner, compensating controls, expiry date and review cadence.

## 5. Reporting and lessons learned
1. Assess NIS2, DORA, GDPR and contractual notification requirements separately for each affected entity and service. For NIS2, identify the competent CSIRT or authority designated under national implementation; do not assume ANSSI is the recipient in every case. Apply the relevant legal trigger and deadline only after confirming applicability and incident classification.
2. Update the dependency inventory, supplier risk record, incident playbook and control improvements.
3. Do not block a release solely because a dependency is older than an arbitrary number of days. Enforce approved version-support, vulnerability, provenance and risk criteria, with documented exceptions.

*This playbook is an exercise template, not a record of an actual incident or regulatory notification.*
