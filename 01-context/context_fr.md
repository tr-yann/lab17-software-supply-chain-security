[Read in English](context_en.md) | Version Française

# Contexte : Risque lié aux dépendances logicielles tierces

## Scénario
« CloudShop » est une plateforme fictive de commerce électronique construite à partir de composants open source et commerciaux en Java, Python et Node.js. L'équipe sécurité doit identifier les composants présents dans les applications publiées et évaluer leur provenance, leurs vulnérabilités et leur intégrité.

## Défi
1. **Visibilité des composants :** l'organisation ne peut pas identifier de manière fiable les versions des dépendances présentes dans chaque application et chaque version publiée.
2. **Intégrité et provenance :** les dépendances proviennent de registres de paquets et de systèmes de build ; l'organisation doit vérifier les sources, l'intégrité, la provenance de construction et l'identité des éditeurs.
3. **Contexte réglementaire :** le décret exécutif américain 14028 a introduit des exigences relatives aux SBOM dans le contexte des achats fédéraux américains et de la chaîne d'approvisionnement logicielle. Le règlement européen sur la cyberrésilience introduit des obligations de cybersécurité et de traitement des vulnérabilités pour les produits comportant des éléments numériques, y compris des exigences relatives aux SBOM pour les fabricants. Aucun de ces textes ne doit être présenté comme une règle générale imposant à chaque éditeur de fournir un SBOM complet à chaque client dans toutes les circonstances.

## Références réglementaires et techniques
- **SLSA :** cadre visant à renforcer l'intégrité des builds et leur provenance ; utiliser la version et le niveau adaptés au niveau d'assurance recherché.
- **NIST SSDF (SP 800-218) :** pratiques de développement logiciel sécurisé.
- **ISO/IEC 27001:2022 :** contrôles pertinents, notamment A.5.21 (gestion de la sécurité de l'information dans la chaîne d'approvisionnement TIC), A.8.25 à A.8.29 (développement et tests sécurisés) et A.8.30 (développement externalisé).

## Critères de réussite
1. **Visibilité :** générer un SBOM lisible par machine pour chaque build ou version définie, en précisant son périmètre et ses limites d'exhaustivité.
2. **Analyse :** analyser le SBOM pour détecter les vulnérabilités connues et prioriser les résultats selon l'exploitabilité, l'exposition et le contexte métier.
3. **Intégrité :** vérifier les sommes de contrôle ou signatures des paquets lorsque cela est pris en charge, et valider la provenance du build ainsi que les identités de signature.
4. **Réponse :** identifier les applications et versions affectées lorsqu'une nouvelle vulnérabilité est publiée, puis désigner des responsables et des échéances de remédiation.

Il s'agit d'un lab d'assurance de la chaîne d'approvisionnement, et non de l'affirmation que la publication d'un SBOM est universellement obligatoire pour chaque fournisseur ou relation client.
