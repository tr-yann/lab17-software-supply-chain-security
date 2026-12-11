[🇬🇧 Read in English](context_en.md) | 🇫🇷 Version Française

# Contexte : Risque des Dépendances Tierces

## Le Scénario
"CloudShop" est une plateforme de commerce électronique. Son équipe de développement utilise des centaines de bibliothèques open-source (Java, Python, Node.js) pour construire son application. Le CISO a récemment lu un article sur une vulnérabilité critique dans une bibliothèque de journalisation populaire (similaire à Log4Shell) et a réalisé qu'il n'avait aucune visibilité sur le code tiers exécuté dans son environnement de production.

## Le Défi
1. **Aucune Visibilité (La "Boîte Noire") :** Le CISO ne peut pas répondre à la question : *"Utilisons-nous la bibliothèque X ? Si oui, dans quelles applications ?"*
2. **Aucune Vérification d'Intégrité :** L'équipe télécharge des bibliothèques directement depuis Internet sans vérifier leurs hashes ou signatures. Un attaquant pourrait avoir altéré la bibliothèque.
3. **Pression Réglementaire :** Le Décret Exécutif Américain 14028 et la Cyber Resilience Act de l'UE exigent désormais que les fournisseurs de logiciels fournissent un Software Bill of Materials (SBOM) à leurs clients.

## Contraintes Réglementaires et de Conformité
- **SLSA 1.0 :** Le framework pour garantir l'intégrité des artefacts logiciels.
- **NIST SSDF (Secure Software Development Framework) :** Norme américaine pour le développement sécurisé de logiciels.
- **ISO 27001 A.8.30 :** Développement externalisé et sécurité de la chaîne d'approvisionnement.

## Critères de Succès
1. **Visibilité :** Générer une liste complète de chaque bibliothèque tierce utilisée dans l'application (le SBOM).
2. **Scan :** Automatiser le scan du SBOM pour détecter les vulnérabilités connues (CVE).
3. **Intégrité :** Vérifier la signature numérique des bibliothèques téléchargées pour s'assurer qu'elles n'ont pas été altérées.
4. **Réponse :** Un playbook pour identifier rapidement les applications affectées lorsqu'une nouvelle vulnérabilité est annoncée.
