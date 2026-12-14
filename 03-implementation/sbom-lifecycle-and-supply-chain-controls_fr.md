[🇬🇧 Read in English](sbom-lifecycle-and-supply-chain-controls_en.md) | 🇫🇷 Version Française

# Cycle de Vie SBOM et Contrôles de Chaîne d'Approvisionnement

## 1. Génération SBOM
- Générer le SBOM au build en format CycloneDX ou SPDX.
- Inclure dépendances directes et transitives, versions, licences et hashes.
- Générer pour images conteneurs et paquets applicatifs.
- Signer le SBOM et le stocker avec l'artefact de build.

## 2. Diffusion et ingestion SBOM
- Publier le SBOM dans le dépôt d'artefacts ou le portail client.
- Ingérer les SBOM fournisseurs et les stocker dans un inventaire central.
- Suivre la couverture SBOM par application et fournisseur.

## 3. Gestion des vulnérabilités et de l'exploitabilité
- Scanner le SBOM avec Grype, Trivy ou équivalent.
- Utiliser VEX pour enregistrer le statut d'exploitabilité et les mentions not affected.
- Suivre CVE, CVSS, EPSS et criticité des actifs.
- Définir des SLA de remédiation par gravité et exposition.

## 4. Contrôles chaîne d'approvisionnement
- Épingler les dépendances et committer les lockfiles.
- Utiliser des allowlists de paquets et registres approuvés.
- Appliquer protection de branche, revue par les pairs et commits signés.
- Générer la provenance SLSA et la vérifier au déploiement.
- Scanner code, dépendances, conteneurs et secrets en CI.
- Signer les images conteneurs et vérifier les signatures avant déploiement.
- Contrôler permissions et secrets des runners CI/CD.

## 5. Exigences fournisseurs et tiers
- Exiger un SBOM des fournisseurs logiciels critiques.
- Revue des questionnaires et attestations fournisseurs.
- Suivre sous-traitants et composants open source.
- Définir les obligations de notification en cas de dépendance compromise.

## 6. Réponse à incident sur dépendance compromise
- Identifier les applications affectées depuis l'inventaire SBOM.
- Bloquer les versions vulnérables et déployer correctifs ou mesures.
- Notifier clients et régulateurs lorsque requis.
- Mettre à jour SBOM, VEX et registre des vulnérabilités.
