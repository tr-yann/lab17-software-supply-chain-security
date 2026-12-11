[🇬🇧 Read in English](incident-playbook_en.md) | 🇫🇷 Version Française

# Playbook de Réponse aux Incidents de la Chaîne d'Approvisionnement

## 1. Le Scénario
Le CISO reçoit une alerte du CERT. Une vulnérabilité critique zero-day (CVSS 10.0) a été découverte dans une bibliothèque de journalisation open-source largement utilisée (similaire à Log4Shell). Du code d'exploitation circule déjà sur Internet.

## 2. Phase 1 : Découverte (2 Premières Heures)
1. **Vérifier le SBOM :** L'équipe de sécurité interroge le dépôt SBOM.
2. **Identifier l'Impact :** Quelles applications dans l'environnement de production utilisent la version vulnérable de cette bibliothèque ?
3. **La Réponse :** Le SBOM révèle que l'Application A (Portail Client) et l'Application C (Facturation Interne) utilisent la version 2.14 de la bibliothèque.

## 3. Phase 2 : Confinement (Heures 2-6)
1. **Blocage Réseau :** Déployer des règles WAF pour bloquer les charges utiles d'exploitation tentant d'atteindre les applications vulnérables.
2. **Patch Virtuel :** Si l'éditeur n'a pas publié de correctif, mettre en œuvre un contrôle compensatoire (ex: désactiver la fonction vulnérable via un flag de configuration).

## 4. Phase 3 : Remédiation (Heures 6-24)
1. **Mettre à Jour la Dépendance :** L'équipe de développement met à jour la bibliothèque vers la version corrigée (ex: version 2.15) et reconstruit les images Docker.
2. **Scan Automatisé :** Le pipeline CI/CD exécute la génération du SBOM et le scan Grype. Le pipeline doit réussir avant le déploiement.
3. **Déployer :** Déployer les nouvelles images de conteneurs en production. Surveiller les logs pour tout comportement anormal.

## 5. Phase 4 : Déclaration
1. **Réglementaire :** Signaler l'incident à l'ANSSI (NIS2) si le système est une entité essentielle.
2. **Post-Mortem :** Mettre à jour la Politique de la Chaîne d'Approvisionnement. Ajouter une règle pour bloquer automatiquement les déploiements si une version de bibliothèque a plus de 30 jours.
