[Read in English](incident-playbook_en.md) | Version Française

# Playbook de réponse aux incidents de la chaîne d'approvisionnement logicielle

## 1. Scénario
Un CERT ou un fournisseur de confiance signale une vulnérabilité critique dans une dépendance open source largement utilisée, et une exploitation pourrait être en cours. Le scénario ci-dessous est fictif. Les noms de produits, versions, applications affectées et délais doivent être remplacés par des faits d'incident vérifiés.

## 2. Phase 1 : découverte et délimitation
1. **Valider l'avis :** confirmer le paquet concerné, les plages de versions, les fonctionnalités vulnérables, les versions corrigées et le statut d'exploitation à partir des avis fournisseurs et des référentiels de vulnérabilités faisant autorité.
2. **Interroger l'inventaire SBOM :** identifier les produits et builds contenant le composant concerné, y compris les dépendances transitives et les images de base des conteneurs lorsque le périmètre le permet.
3. **Confirmer l'exposition :** déterminer si le code vulnérable est présent, accessible, activé et exposé dans chaque service affecté. Distinguer une correspondance d'inventaire d'une exploitabilité ou compromission confirmée.
4. **Préserver les preuves :** conserver l'avis, la version du SBOM, le digest du build, les métadonnées du paquet, la version de la base d'analyse et les horodatages.

## 3. Phase 2 : confinement
1. Appliquer des mesures proportionnées telles que des règles WAF, la désactivation d'une fonctionnalité, des restrictions réseau ou l'isolation temporaire du service lorsque cela est techniquement approprié.
2. Vérifier que les mesures compensatoires ne créent pas de risques inacceptables pour la disponibilité, la sécurité ou l'intégrité des données.
3. Renforcer la supervision des indicateurs pertinents et préserver les journaux. Ne pas supposer qu'une règle WAF atténue entièrement la vulnérabilité.
4. Informer les responsables de service, la cellule de crise, Juridique/Conformité et les fournisseurs concernés selon le processus de gestion des incidents.

## 4. Phase 3 : remédiation et vérification
1. Mettre à niveau vers une version corrigée prise en charge par le fournisseur ou appliquer la mesure recommandée par celui-ci. Ne pas sélectionner une version au seul motif qu'elle est plus récente.
2. Reconstruire les artefacts affectés depuis des sources et environnements de build fiables. Générer un nouveau SBOM et une nouvelle preuve de provenance.
3. Exécuter les tests, analyses de dépendances et analyses d'images sur le nouveau digest immuable de l'artefact.
4. Vérifier le déploiement, surveiller toute réapparition et conserver l'approbation du changement, les résultats d'analyse et les preuves de déploiement.
5. Si une remédiation immédiate est impossible, documenter le responsable du risque, les mesures compensatoires, la date d'expiration et la périodicité de revue.

## 5. Déclaration et retour d'expérience
1. Évaluer séparément les obligations de notification NIS2, DORA, RGPD et contractuelles pour chaque entité et service affectés. Pour NIS2, identifier le CSIRT ou l'autorité compétente désigné par la transposition nationale ; ne pas supposer que l'ANSSI est le destinataire dans tous les cas. N'appliquer le fait générateur et le délai juridique pertinents qu'après confirmation de l'applicabilité et de la classification de l'incident.
2. Mettre à jour l'inventaire des dépendances, le registre des risques fournisseurs, le playbook incident et les améliorations de contrôle.
3. Ne pas bloquer une livraison au seul motif qu'une dépendance dépasse un nombre arbitraire de jours. Appliquer des critères approuvés de support des versions, de vulnérabilité, de provenance et de risque, avec des dérogations documentées.

*Ce playbook est un modèle d'exercice et non le compte rendu d'un incident réel ou d'une déclaration réglementaire.*
