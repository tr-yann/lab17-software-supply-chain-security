[🇬🇧 Read in English](supply-chain-policy_en.md) | 🇫🇷 Version Française

# Politique de Sécurité de la Chaîne d'Approvisionnement Logicielle

## 1. Objectif
Cette politique définit les exigences de sécurité pour l'acquisition, la construction et le déploiement de composants logiciels. Elle atténue le risque d'attaques de la chaîne d'approvisionnement (ex: SolarWinds, Log4j).

## 2. Exigences pour les Développeurs
- **Aucun Téléchargement Direct :** Il est interdit aux développeurs de télécharger des bibliothèques directement depuis Internet sur leurs machines locales.
- **Dépôt Approuvé :** Toutes les bibliothèques tierces doivent être extraites du dépôt d'artefacts interne et vérifié de l'entreprise (ex: Nexus, Artifactory).
- **Épinglage des Dépendances :** Les développeurs doivent spécifier les versions exactes dans leurs fichiers de configuration (ex: `requirements.txt`, `pom.xml`). L'utilisation de versions génériques (`*` ou `latest`) est strictement interdite.

## 3. Exigences pour le Pipeline CI/CD
- **Génération de SBOM :** Chaque build doit générer un Software Bill of Materials en utilisant Syft.
- **Scan des Vulnérabilités :** Chaque build doit être scanné en utilisant Grype. Si une vulnérabilité CRITIQUE est trouvée, le build doit échouer.
- **Signature d'Artefact :** Chaque image de conteneur doit être signée en utilisant Cosign (SLSA Niveau 2).

## 4. Exigences pour les Fournisseurs
- Tous les fournisseurs de logiciels doivent fournir un SBOM valide au format CycloneDX ou SPDX avant que leur logiciel puisse être déployé dans l'environnement de l'entreprise.
