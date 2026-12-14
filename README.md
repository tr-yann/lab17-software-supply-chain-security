# Lab 17: Software Supply Chain Security (SLSA & SBOM)

🇬🇧 English Version (Scroll down for 🇫🇷 French Version)

## Business Problem
A company's software development team frequently uses open-source libraries. The CISO is concerned about "Supply Chain Attacks" (like Log4j or SolarWinds), where a compromised third-party dependency introduces a backdoor into the company's software. The team needs a way to generate a Software Bill of Materials (SBOM) and scan it for vulnerabilities before the software is deployed.

## Key Features
- **SBOM Generation:** Using tools like Anchore Syft to automatically generate a Software Bill of Materials for a container image.
- **Vulnerability Scanning:** Using Anchore Grype to scan the SBOM against known vulnerability databases.
- **SLSA Framework:** Explaining the Supply Chain Levels for Software Artifacts (SLSA 1.0) and how to achieve higher levels of trust.
- **Incident Response:** A playbook for responding to a "Zero-Day" in a third-party library (e.g., a new Log4j vulnerability).

## Repository Structure
- `01-context/`: The supply chain risk scenario.
- `02-architecture/`: The SLSA framework and the SBOM architecture.
- `03-implementation/`: Shell scripts to generate the SBOM and scan for vulnerabilities.
- `04-operations/`: The incident response playbook for compromised dependencies.
- `05-governance/`: The Supply Chain Security policy.

---

<details>
<summary><b>🇫🇷 Cliquez ici pour lire la version française</b></summary>

<br>

# Lab 17 : Sécurité de la Chaîne d'Approvisionnement Logicielle (SLSA & SBOM)

## Le Problème Métier
L'équipe de développement logiciel d'une entreprise utilise fréquemment des bibliothèques open-source. Le CISO s'inquiète des "attaques de la chaîne d'approvisionnement" (comme Log4j ou SolarWinds), où une dépendance tierce compromise introduit une porte dérobée dans le logiciel de l'entreprise. L'équipe a besoin d'un moyen de générer un Software Bill of Materials (SBOM) et de le scanner pour détecter les vulnérabilités avant le déploiement du logiciel.

## Fonctionnalités Clés
- **Génération de SBOM :** Utilisation d'outils comme Anchore Syft pour générer automatiquement une nomenclature logicielle (SBOM) pour une image de conteneur.
- **Scan des Vulnérabilités :** Utilisation d'Anchore Grype pour scanner le SBOM par rapport aux bases de données de vulnérabilités connues.
- **Framework SLSA :** Explication des Supply Chain Levels for Software Artifacts (SLSA 1.0) et comment atteindre des niveaux de confiance plus élevés.
- **Réponse aux Incidents :** Un playbook pour répondre à un "Zero-Day" dans une bibliothèque tierce (ex: une nouvelle vulnérabilité Log4j).

## Structure du Répertoire
- `01-context/` : Le scénario de risque de la chaîne d'approvisionnement.
- `02-architecture/` : Le framework SLSA et l'architecture SBOM.
- `03-implementation/` : Scripts shell pour générer le SBOM et scanner les vulnérabilités.
- `04-operations/` : Le playbook de réponse aux incidents pour les dépendances compromises.
- `05-governance/` : La politique de sécurité de la chaîne d'approvisionnement.

</details>




**Additional artifacts:** SBOM lifecycle and supply chain controls under 03-implementation.
**Artefacts additionnels :** cycle de vie SBOM et contrôles chaîne d'approvisionnement dans 03-implementation.
