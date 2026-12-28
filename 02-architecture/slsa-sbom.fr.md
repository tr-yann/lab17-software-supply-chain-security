[Read in English](slsa-sbom.en.md) | Version Française

# Architecture SLSA et SBOM

## 1. Nomenclature logicielle (SBOM)
Un SBOM est un inventaire lisible par machine des composants logiciels d'un produit ou d'un build défini. Son utilité dépend du périmètre, de la méthode de génération et de son exhaustivité. Préciser si le SBOM couvre les dépendances directes et transitives, les paquets du système d'exploitation, les bibliothèques applicatives, les outils de build et les composants d'exécution. Ne pas présenter un SBOM comme exhaustif sans avoir validé sa couverture.

## 2. Cadre SLSA
SLSA (Supply-chain Levels for Software Artifacts) est un cadre communautaire de l'OpenSSF visant à améliorer l'intégrité de la chaîne d'approvisionnement logicielle et la provenance des builds. La Build Track de SLSA v1.0 définit trois niveaux d'assurance :
- **Build L1 :** génération d'une provenance du build.
- **Build L2 :** provenance générée et authentifiée par une plateforme de build hébergée.
- **Build L3 :** protection renforcée de la plateforme de build contre l'altération et respect des exigences supplémentaires définies par le référentiel.

Les niveaux SLSA ne constituent pas un score générique de maturité et ne peuvent pas être déduits de la seule signature d'une image. Indiquer la version SLSA, le parcours et les exigences effectivement atteintes.

## 3. Workflow SBOM et artefacts
1. **Build :** un développeur soumet les changements sources au moyen du dépôt et du processus de revue approuvés.
2. **Provenance du build :** la plateforme CI/CD hébergée consigne le processus de construction et génère une provenance adaptée au niveau SLSA visé.
3. **Génération du SBOM :** Syft inventorie l'image conteneur ou les artefacts définis et produit un fichier SPDX ou CycloneDX.
4. **Analyse :** Grype évalue le SBOM au regard des bases de vulnérabilités et avis de paquets configurés. Consigner les versions des bases et l'heure d'analyse ; ne pas présenter l'analyse comme limitée à la NVD.
5. **Signature et attestation :** Cosign signe l'image et/ou associe des attestations vérifiables de provenance et de SBOM. Une signature valide établit l'intégrité de l'artefact signé et l'identité du signataire ; elle ne prouve ni l'exhaustivité du SBOM ni la sécurité du logiciel.
6. **Stockage :** conserver l'image, le SBOM, la provenance, les signatures et les résultats d'analyse ensemble, avec des liens par empreintes immuables.

## 4. Vérification
Vérifier l'empreinte de l'image, l'identité du signataire, la provenance, l'empreinte de l'objet SBOM et les résultats d'analyse avant publication. Définir comment les exceptions sont approuvées, limitées dans le temps et réexaminées lors de la divulgation de nouvelles vulnérabilités.

## Limites de l'implémentation actuelle du lab

L'implémentation reproductible de ce dépôt construit une image locale de démonstration, génère un SBOM avec Syft et l'analyse avec Grype au moyen des scripts shell documentés. L'architecture ci-dessus décrit un workflow cible plus large. Ce dépôt ne génère ni ne vérifie actuellement de provenance SLSA, ne signe pas les images ou attestations avec Cosign, ne publie pas d'artefacts dans un registre et n'impose pas ces contrôles dans un pipeline CI/CD de livraison hébergé. Ne revendiquer aucun niveau SLSA atteint ni assurance de livraison en production sans implémentation et preuves distinctes.


## Assurance structurelle CycloneDX et liaison à l'image

Le pipeline CI valide le document CycloneDX généré avant l'analyse des vulnérabilités. La validation vérifie la version de spécification prise en charge, l'identité des composants, la syntaxe des Package URLs, les algorithmes de hachage et longueurs de condensat pris en charge, les doublons de bom-ref et la résolution des références de dépendance.

Un manifeste distinct lie l'empreinte SHA-256 du SBOM à l'identifiant de l'image Docker locale et à sa référence. Le manifeste est conservé comme artefact CI pendant 30 jours. Cela améliore la traçabilité entre l'inventaire des composants analysés et l'image construite.

Le manifeste est explicitement **non signé**. Une empreinte stockée à côté d'un SBOM ne constitue ni une signature numérique, ni un horodatage de confiance, ni une attestation de build SLSA. L'assurance en production exige une identité de signature/attestation sécurisée séparément, une provenance vérifiable et l'application de politiques.
