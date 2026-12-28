[Read in English](retrospective_en.md) | Version Française

# Retour d'Expérience : Lab 17

## Ce qui a bien fonctionné
- **La Puissance du SBOM :** La génération du SBOM (Software Bill of Materials) change la donne. Elle transforme un environnement chaotique en une base de données interrogeable. Lorsqu’un nouvel avis de vulnérabilité est publié, un SBOM à jour peut aider à identifier les composants et versions potentiellement concernés. Les résultats doivent toutefois être validés au regard de l’usage du produit, de l’accessibilité des dépendances, de l’exploitabilité et de l’état de remédiation.
- **Sécurité Shift Left :** L'intégration de Syft et Grype peut améliorer la visibilité sur les composants et identifier des vulnérabilités connues dans les artefacts analysés. Elle n'empêche pas tout code vulnérable d'atteindre la production ; les affirmations relatives au blocage des livraisons, à la provenance et à l'intégrité doivent correspondre aux contrôles et artefacts effectivement testés.

## Ce que je ferais différemment
- **Remédiation Automatisée :** J'ajouterais une configuration Dependabot pour créer automatiquement des Pull Requests lorsqu'une bibliothèque est obsolète ou vulnérable.
- **Ingestion des SBOM Fournisseurs :** Je construirais un pipeline pour ingérer et scanner automatiquement les SBOM fournis par les fournisseurs tiers (comme Salesforce ou Microsoft), pas seulement notre code interne.

## Risques Résiduels
- **Le Problème des Zero-Days :** Les SBOM ne vous protègent que contre les vulnérabilités *connues*. Si un zero-day est découvert dans une bibliothèque, le SBOM ne sera d'aucune aide tant que la CVE n'est pas publiée.
- **Prolifération des SBOM :** Si l'entreprise construit 1 000 applications, stocker et interroger 1 000 SBOM nécessite une plateforme de données solide. Nous aurions besoin d'un outil de gestion dédié aux SBOM.

## Note sur les preuves et l'interprétation

Un SBOM améliore la visibilité des composants, mais n'empêche pas à lui seul du code vulnérable d'atteindre la production, n'identifie pas toutes les vulnérabilités et n'établit pas l'intégrité du logiciel. Les affirmations relatives au blocage des livraisons, à la provenance, à la signature et à la vérification doivent être limitées aux étapes CI et artefacts effectivement testés.
