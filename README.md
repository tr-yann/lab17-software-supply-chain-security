# Lab 17: Software Supply Chain Security (SLSA & SBOM)

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
A company's software development team frequently uses open-source libraries. The CISO is concerned about "Supply Chain Attacks" (like Log4j or SolarWinds), where a compromised third-party dependency introduces a backdoor into the company's software. The team needs a way to generate a Software Bill of Materials (SBOM) and scan it for vulnerabilities before the software is deployed.

## Key Features
- **SBOM Generation:** Using tools like Anchore Syft to automatically generate a Software Bill of Materials for a container image.
- **Vulnerability Scanning:** Using Anchore Grype to scan the SBOM against known vulnerability databases.
- **SLSA Framework:** Explaining the Supply Chain Levels for Software Artifacts (SLSA 1.0) and how to achieve higher levels of trust.
- **Incident Response:** A playbook for responding to a "Zero-Day" in a third-party library (e.g., a new Log4j vulnerability).

## Reproduce the SBOM workflow

From the implementation directory:

```bash
cd 03-implementation
docker build -t cloudshop-app:latest .
docker run -d --rm --name cloudshop-demo -p 127.0.0.1:8080:8080 cloudshop-app:latest
curl --fail http://127.0.0.1:8080/health
bash generate_sbom.sh
bash scan_vulnerabilities.sh
docker stop cloudshop-demo
```

Install Anchore Syft and Grype before running the scripts. The Grype command is a blocking gate at the configured severity (high by default); a non-zero result must be investigated and remediated, not suppressed. The demo image runs as UID 10001 and exposes its service only through a loopback port in the example command. The sample Dockerfile uses a readable Python base tag; production pipelines should pin approved base images by digest and record provenance.

## Post-quantum supplier assurance / Assurance des fournisseurs pour la transition post-quantique

The supplier-assurance work also covers cryptographic dependencies: PQC roadmaps, hybrid protocol support, certificate and signing services, HSM/firmware constraints, crypto-agility, upgrade evidence and non-upgradable components. Supplier statements should be corroborated by product-specific technical evidence.

L’assurance fournisseurs couvre également les dépendances cryptographiques : feuilles de route PQC, support des protocoles hybrides, services de certificats et de signature, contraintes HSM/micrologiciels, agilité cryptographique, preuves de mise à niveau et composants non évolutifs. Les déclarations des fournisseurs doivent être corroborées par des éléments techniques propres aux produits.

## Repository Structure
- `01-context/`: The supply chain risk scenario.
- `02-architecture/`: The SLSA framework and the SBOM architecture.
- `03-implementation/`: Shell scripts to generate the SBOM and scan for vulnerabilities.
- `04-operations/`: The incident response playbook for compromised dependencies.
- `05-governance/`: The Supply Chain Security policy.

---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 17 : Sécurité de la Chaîne d'Approvisionnement Logicielle (SLSA & SBOM)

## Le Problème Métier
L'équipe de développement logiciel d'une entreprise utilise fréquemment des bibliothèques open-source. Le CISO s'inquiète des "attaques de la chaîne d'approvisionnement" (comme Log4j ou SolarWinds), où une dépendance tierce compromise introduit une porte dérobée dans le logiciel de l'entreprise. L'équipe a besoin d'un moyen de générer un Software Bill of Materials (SBOM) et de le scanner pour détecter les vulnérabilités avant le déploiement du logiciel.

## Fonctionnalités Clés
- **Génération de SBOM :** Utilisation d'outils comme Anchore Syft pour générer automatiquement une nomenclature logicielle (SBOM) pour une image de conteneur.
- **Scan des Vulnérabilités :** Utilisation d'Anchore Grype pour scanner le SBOM par rapport aux bases de données de vulnérabilités connues.
- **Framework SLSA :** Explication des Supply Chain Levels for Software Artifacts (SLSA 1.0) et comment atteindre des niveaux de confiance plus élevés.
- **Réponse aux Incidents :** Un playbook pour répondre à un "Zero-Day" dans une bibliothèque tierce (ex: une nouvelle vulnérabilité Log4j).

## Reproduire le workflow SBOM

Depuis le répertoire d'implémentation :

```bash
cd 03-implementation
docker build -t cloudshop-app:latest .
docker run -d --rm --name cloudshop-demo -p 127.0.0.1:8080:8080 cloudshop-app:latest
curl --fail http://127.0.0.1:8080/health
bash generate_sbom.sh
bash scan_vulnerabilities.sh
docker stop cloudshop-demo
```

Installer Anchore Syft et Grype avant l'exécution des scripts. Grype constitue un contrôle bloquant au niveau de sévérité configuré (élevé par défaut) ; tout résultat non nul doit être analysé et corrigé, et non masqué. L'image de démonstration s'exécute avec l'UID 10001 et le port n'est publié que sur l'interface locale dans l'exemple. Le Dockerfile utilise un tag Python lisible ; les pipelines de production doivent épingler les images de base par digest approuvé et conserver les preuves de provenance.

## Structure du Répertoire
- `01-context/` : Le scénario de risque de la chaîne d'approvisionnement.
- `02-architecture/` : Le framework SLSA et l'architecture SBOM.
- `03-implementation/` : Scripts shell pour générer le SBOM et scanner les vulnérabilités.
- `04-operations/` : Le playbook de réponse aux incidents pour les dépendances compromises.
- `05-governance/` : La politique de sécurité de la chaîne d'approvisionnement.

</details>




**Additional artifacts:** SBOM lifecycle and supply chain controls under 03-implementation.
**Artefacts additionnels :** cycle de vie SBOM et contrôles chaîne d'approvisionnement dans 03-implementation.

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE_EN_FR.md)


## Governance and assurance work product / Livrable de gouvernance et d'assurance

- [software supply chain assurance governance (EN/FR)](05-governance/software-supply-chain-assurance-governance_en_fr.md)


## Scenario status / Statut du scénario

The company, application image, dependency set and vulnerability results are illustrative training material. SBOM and scan outputs are limited to the exact artefacts and tool/database versions used in the exercise; they are not a complete assurance statement for a real software product.

L’entreprise, l’image applicative, les dépendances et les résultats de vulnérabilité sont des supports pédagogiques illustratifs. Les SBOM et résultats de scan sont limités aux artefacts précis ainsi qu’aux versions des outils et bases de données utilisées dans l’exercice ; ils ne constituent pas une déclaration d’assurance complète pour un produit logiciel réel.
