[Lire en Français](context_fr.md) | English Version

# Context: Third-Party Software Dependency Risk

## Scenario
"CloudShop" is a fictional e-commerce platform built with open-source and commercial components across Java, Python and Node.js. The security team needs to identify which components are present in released applications and assess their provenance, vulnerabilities and integrity.

## The Challenge
1. **Component visibility:** The organisation cannot reliably identify which dependency versions are present in each application and release.
2. **Integrity and provenance:** Dependencies are obtained from package registries and build systems; the organisation needs controls to verify source, integrity, build provenance and publisher identity.
3. **Regulatory context:** US Executive Order 14028 introduced SBOM-related requirements in the US federal procurement and software-supply-chain context. The EU Cyber Resilience Act introduces cybersecurity and vulnerability-handling obligations for products with digital elements, including SBOM-related requirements for manufacturers. Neither instrument should be described as a blanket rule requiring every software vendor to provide a complete SBOM to every customer in all circumstances.

## Regulatory and Technical References
- **SLSA:** A framework for improving build integrity and provenance; use the relevant version and level for the required assurance.
- **NIST SSDF (SP 800-218):** Secure software development practices.
- **ISO/IEC 27001:2022:** Relevant controls include A.5.21 (managing information security in the ICT supply chain), A.8.25-A.8.29 (secure development and testing), and A.8.30 (outsourced development).

## Success Criteria
1. **Visibility:** Generate a machine-readable SBOM for each defined build or release and record its scope and completeness limitations.
2. **Scanning:** Scan the SBOM for known vulnerabilities and triage results using exploitability, exposure and business context.
3. **Integrity:** Verify package checksums or signatures where supported, and validate build provenance and signing identities.
4. **Response:** Identify affected applications and releases when a new vulnerability is disclosed, then assign remediation owners and deadlines.

This is a supply-chain assurance lab, not a claim that SBOM publication is universally mandatory for every vendor or customer relationship.
