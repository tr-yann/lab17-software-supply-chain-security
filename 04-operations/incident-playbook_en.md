[🇫🇷 Lire en Français](incident-playbook_fr.md) | 🇬🇧 English Version

# Supply Chain Incident Response Playbook

## 1. The Scenario
The CISO receives an alert from the CERT. A critical zero-day vulnerability (CVSS 10.0) has been discovered in a widely used open-source logging library (similar to Log4Shell). Exploit code is already circulating on the internet.

## 2. Phase 1: Discovery (First 2 Hours)
1. **Check the SBOM:** The security team queries the SBOM repository. 
2. **Identify the Impact:** Which applications in the production environment use the vulnerable version of this library?
3. **The Answer:** The SBOM reveals that Application A (Customer Portal) and Application C (Internal Billing) use version 2.14 of the library.

## 3. Phase 2: Containment (Hours 2-6)
1. **Network Blocking:** Deploy WAF rules to block exploit payloads attempting to reach the vulnerable applications.
2. **Virtual Patching:** If the vendor has not released a patch, put in place a compensating control (e.g., disabling the vulnerable feature via a configuration flag).

## 4. Phase 3: Remediation (Hours 6-24)
1. **Update the Dependency:** The development team updates the library to the patched version (e.g., version 2.15) and rebuilds the Docker images.
2. **Automated Scanning:** The CI/CD pipeline runs the SBOM generation and Grype scan. The pipeline must pass before deployment.
3. **Deploy:** Deploy the new container images to production. Monitor logs for any anomalous behavior.

## 5. Phase 4: Reporting
1. **Regulatory:** Report the incident to the ANSSI (NIS2) if the system is an essential entity.
2. **Post-Mortem:** Update the Supply Chain Policy. Add a rule to automatically block deployments if a library version is older than 30 days.
