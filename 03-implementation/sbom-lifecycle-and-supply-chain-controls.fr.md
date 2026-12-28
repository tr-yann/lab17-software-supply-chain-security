[Read in English](sbom-lifecycle-and-supply-chain-controls_en.md) | Version Française

# Cycle de vie des SBOM et contrôles de la chaîne d'approvisionnement logicielle

> **Orientations sur l'état cible :** les contrôles ci-dessous décrivent un workflow organisationnel possible. Ils ne sont pas tous implémentés dans ce dépôt. Le lab actuel démontre la construction locale d'une image conteneur, la génération d'un SBOM avec Syft et l'analyse de vulnérabilités avec Grype au moyen des scripts documentés. Il n'implémente pas actuellement la publication de SBOM signés, la génération ou la vérification de provenance SLSA, la signature d'images avec Cosign, un inventaire central de SBOM ni l'application de contrôles dans une CI/CD de production.

## 1. Génération des SBOM
- Générer un SBOM au moment du build dans un format CycloneDX ou SPDX pris en charge.
- Définir si le SBOM couvre les dépendances directes et transitives, les paquets du système d'exploitation, les dépendances de build et les images de base des conteneurs.
- Enregistrer la révision source, l'identité du build, le digest de l'artefact, les versions des outils et l'heure de génération.
- Considérer un SBOM comme un instantané d'inventaire, et non comme la preuve que les composants sont sûrs, complets ou exploitables.

## 2. Diffusion et ingestion des SBOM
- Publier les SBOM uniquement via un dépôt d'artefacts ou un canal client approuvé, avec contrôle d'accès et protection de l'intégrité.
- Intégrer les SBOM fournisseurs à un inventaire après validation du format, de la provenance, du périmètre et de l'actualité.
- Suivre la couverture des SBOM et les lacunes connues par application, version et fournisseur.

## 3. Gestion des vulnérabilités et de l'exploitabilité
- Analyser les SBOM avec Grype, Trivy ou un outil équivalent, en enregistrant les versions des bases de données et les horodatages d'analyse.
- Utiliser VEX lorsque cela est pris en charge afin de communiquer le statut d'exploitabilité et les preuves justifiant les déclarations « non affecté » ou « affecté ».
- Corréler CVE, CVSS, EPSS, accessibilité du code, exposition, criticité de l'actif et mesures d'atténuation disponibles ; ne pas utiliser un score unique comme méthode complète de priorisation.
- Définir les objectifs de remédiation selon la gravité, l'exposition, l'exploitabilité, l'impact métier et les obligations applicables. Documenter les dérogations et les responsables de risque.

## 4. Contrôles d'assurance de la chaîne d'approvisionnement
- Épingler les dépendances et maintenir des lockfiles lorsque l'écosystème le permet.
- Utiliser des sources de paquets approuvées et des protections contre la confusion de dépendances et le typosquatting.
- Appliquer la protection des branches, la revue par les pairs et des contrôles appropriés de signature des commits ou versions.
- Lorsque cela est implémenté, générer et vérifier la provenance SLSA ; ne pas revendiquer un niveau SLSA sans preuve du respect des exigences correspondantes.
- Analyser le code source, les dépendances, les conteneurs et les secrets dans le workflow CI réellement utilisé.
- Lorsque cela est implémenté, signer les artefacts et vérifier les signatures avant déploiement.
- Restreindre les permissions des runners CI/CD, isoler les charges de travail et protéger les secrets.

## 5. Exigences fournisseurs et tiers
- Définir des exigences proportionnées de SBOM et de divulgation des vulnérabilités pour les fournisseurs critiques et les types de produits concernés.
- Évaluer les attestations et preuves de sécurité des fournisseurs selon leur périmètre, date, indépendance et limites.
- Suivre les sous-traitants importants, composants open source et dépendances en fin de support.
- Définir les obligations contractuelles de notification, coopération, remédiation et réversibilité.

## 6. Réponse à incident sur une dépendance compromise
- Identifier les applications et versions affectées à partir de l'inventaire des composants disponible.
- Vérifier si le composant vulnérable est présent, accessible et exposé avant de choisir une mesure de confinement.
- Déployer un correctif pris en charge par le fournisseur ou une mesure proportionnée dans le cadre de la gestion des changements.
- Évaluer les notifications clients, contractuelles et réglementaires pour chaque entité et service affectés.
- Mettre à jour le SBOM, l'enregistrement VEX, le registre des vulnérabilités et les preuves d'incident.

