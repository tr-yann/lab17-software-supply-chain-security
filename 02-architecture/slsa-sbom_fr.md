[🇬🇧 Read in English](slsa-sbom_en.md) | 🇫🇷 Version Française

# Architecture SLSA et SBOM

## 1. Qu'est-ce qu'un SBOM ?
Un Software Bill of Materials (SBOM) est comme une liste d'ingrédients pour un logiciel. Il liste chaque bibliothèque open-source, dépendance et version qui composent votre application. Sans SBOM, lorsqu'une nouvelle vulnérabilité est annoncée (ex: Log4Shell), vous n'avez aucune idée si vous êtes affecté.

## 2. Le Framework SLSA
SLSA (Supply-chain Levels for Software Artifacts) est un framework de sécurité développé par Google pour garantir l'intégrité des logiciels. Il comporte quatre niveaux :
- **SLSA 1 :** Documentation du processus de build.
- **SLSA 2 :** Service de build hébergé et provenance signée.
- **SLSA 3 :** Plateforme de build durcie (empêche l'altération).
- **SLSA 4 :** Revue à deux parties et builds hermétiques.

## 3. Le Workflow de Génération du SBOM
1. **Build :** Le développeur commit le code sur GitHub.
2. **Conteneurisation :** Le pipeline CI/CD construit une image Docker.
3. **Génération du SBOM :** Le pipeline exécute **Syft** pour scanner l'image Docker et générer un SBOM au format SPDX ou CycloneDX.
4. **Scan du SBOM :** Le pipeline exécute **Grype** pour comparer le SBOM à la base de données nationale des vulnérabilités (NVD).
5. **Signature :** Le SBOM est signé avec **Cosign** pour prouver qu'il n'a pas été altéré.
6. **Stockage :** Le SBOM signé est stocké dans le dépôt d'artefacts à côté de l'image de conteneur.
