[Read in English](supply-chain-policy_en.md) | Version Française

# Politique de sécurité de la chaîne d'approvisionnement logicielle

## 1. Objectif
Cette politique définit des exigences fondées sur les risques pour l'acquisition, la construction, la signature et le déploiement de composants logiciels. Elle vise à réduire l'exposition aux dépendances compromises, aux paquets malveillants, aux composants vulnérables et aux processus de build non fiables.

## 2. Exigences pour les développeurs
- **Sources approuvées :** obtenir les dépendances auprès de registres de paquets approuvés ou du dépôt d'artefacts vérifié de l'organisation. Tout téléchargement direct exige une exception approuvée et doit être consigné.
- **Épinglage des dépendances :** épingler les versions et utiliser des fichiers de verrouillage ou des contrôles équivalents de reproductibilité lorsque cela est pris en charge. Vérifier l'intégrité des paquets et l'identité de l'éditeur lorsque ces informations sont disponibles.
- **Revue :** examiner les nouvelles dépendances selon leur provenance, leur maintenance, leur licence, leur exposition aux vulnérabilités et leur nécessité métier.

## 3. Exigences du pipeline CI/CD
- **SBOM :** générer un SBOM pour chaque artefact de publication défini, en documentant son périmètre et les limites connues de couverture.
- **Analyse des vulnérabilités :** analyser les dépendances et les images avec les outils approuvés. Les constats critiques bloquent la publication, sauf exception documentée et limitée dans le temps, approuvée par le propriétaire du risque habilité.
- **Provenance :** générer et vérifier la provenance du build au moyen de la plateforme hébergée. Indiquer la version et le niveau SLSA effectivement atteints.
- **Signature des artefacts :** signer les artefacts de publication et associer, lorsque cela est pris en charge, des attestations vérifiables de provenance et de SBOM. La signature seule ne démontre pas la conformité SLSA.

## 4. Exigences fournisseurs
- Exiger un SBOM, un inventaire des composants ou une transparence équivalente sur les dépendances auprès des fournisseurs et pour les produits lorsque cela est proportionné au risque et techniquement disponible.
- Pour les logiciels à haut risque ou critiques, définir contractuellement le format et le périmètre du SBOM, la fréquence de mise à jour, la notification des vulnérabilités, les preuves de provenance, les droits d'audit et les attentes de remédiation.
- Consigner les exceptions approuvées lorsqu'un fournisseur ne peut pas fournir les artefacts demandés ; évaluer les mesures compensatoires et revoir périodiquement l'exception.

## 5. Gouvernance et dérogations
Désigner un responsable pour chaque risque matériel de la chaîne d'approvisionnement logicielle. Conserver les preuves des revues de dépendances, analyses, signatures, vérifications de provenance, exceptions et remédiations. Revoir la politique au moins une fois par an et après tout incident majeur de chaîne d'approvisionnement.
