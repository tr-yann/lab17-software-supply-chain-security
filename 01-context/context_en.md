[🇫🇷 Lire en Français](context_fr.md) | 🇬🇧 English Version

# Context: Third-Party Dependency Risk

## The Scenario
"CloudShop" is an e-commerce platform. Their development team uses hundreds of open-source libraries (Java, Python, Node.js) to build their application. The CISO recently read about a critical vulnerability in a popular logging library (similar to Log4Shell) and realized they have no visibility into what third-party code is running in their production environment.

## The Challenge
1. **No Visibility (The "Black Box"):** The CISO cannot answer the question: *"Do we use library X? If so, in which applications?"*
2. **No Integrity Check:** The team downloads libraries directly from the internet without verifying their hashes or signatures. An attacker could have tampered with the library.
3. **Regulatory Pressure:** The US Executive Order 14028 and the EU Cyber Resilience Act now mandate that software vendors provide a Software Bill of Materials (SBOM) to their customers.

## Regulatory and Compliance Constraints
- **SLSA 1.0:** The framework for ensuring the integrity of software artifacts.
- **NIST SSDF (Secure Software Development Framework):** US standard for secure software development.
- **ISO 27001 A.8.30:** Outsourced development and supply chain security.

## Success Criteria
1. **Visibility:** Generate a complete list of every third-party library used in the application (the SBOM).
2. **Scanning:** Automate the scanning of the SBOM to detect known vulnerabilities (CVEs).
3. **Integrity:** Verify the digital signature of the downloaded libraries to ensure they haven't been tampered with.
4. **Response:** A playbook to quickly identify affected applications when a new vulnerability is announced.
