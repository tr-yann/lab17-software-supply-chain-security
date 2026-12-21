# Software supply chain assurance governance

**Status:** Illustrative portfolio artefact. SBOM and scan outputs are evidence inputs, not proof that software is safe.

## Supplier and component assurance
Record supplier, component, version, package source, licence, maintainer status, transitive dependencies, known vulnerabilities, support lifecycle and criticality to the product. Distinguish direct from transitive dependencies.

## Release decision gates
| Gate | Evidence | Decision |
|---|---|---|
| Intake | Approved source, licence and maintainer review | Accept / reject component |
| Build | Controlled build environment and pinned dependencies | Permit build |
| Verification | SBOM, vulnerability scan, provenance and integrity checks | Pass / remediate / exception |
| Release | Risk review, signing and release approval | Authorise release |
| Monitoring | New advisories, exploitability and supplier notices | Reassess / mitigate / withdraw |

## Vulnerability response
Identify affected versions and products; validate reachability and exploitability; assess business exposure; identify fixed versions or mitigations; test compatibility; deploy through controlled change; verify; communicate status; update SBOM and records.

## Exception controls
Exceptions require a named product owner, rationale, affected releases, compensating controls, expiry, monitoring plan, approval and customer/regulatory impact assessment where applicable. A scanner suppression is not risk acceptance.

## Post-quantum and cryptographic supplier readiness

For cryptographic libraries, signing services, certificate authorities, HSMs, firmware and managed services, request a dated migration roadmap and technical evidence rather than a yes/no readiness statement. Record supported post-quantum standards and hybrid modes, protocol and product versions, certificate/signature dependencies, firmware and hardware limitations, crypto-agility, upgrade and rollback paths, validation status, end-of-support dates and subcontractor dependencies. Require suppliers to disclose systems that cannot be upgraded and their mitigation or replacement plan. Reassess this evidence continuously as products and standards change.

## Metrics
Critical components with maintained ownership; release coverage by SBOM; unresolved exploitable vulnerabilities; remediation age; exceptions nearing expiry; build provenance coverage; supplier response time.

## Assurance questions
Can each release be traced to source and build inputs? Are dependencies and licences reviewed? Are scan failures investigated rather than suppressed? Can affected products be identified quickly when an advisory is published?


---

# Gouvernance de l'assurance de la chaîne d'approvisionnement logicielle

**Statut :** livrable illustratif de portfolio. Les SBOM et résultats de scan sont des éléments de preuve, pas une garantie d'innocuité du logiciel.

## Assurance des fournisseurs et composants
Consigner fournisseur, composant, version, source du paquet, licence, statut du mainteneur, dépendances transitives, vulnérabilités connues, cycle de support et criticité pour le produit. Distinguer dépendances directes et transitives.

## Étapes de décision avant livraison
| Étape | Preuve | Décision |
|---|---|---|
| Entrée | Source approuvée, licence et revue du mainteneur | Accepter / rejeter le composant |
| Construction | Environnement maîtrisé et dépendances figées | Autoriser la construction |
| Vérification | SBOM, scan, provenance et intégrité | Valider / corriger / dérogation |
| Livraison | Revue du risque, signature et approbation | Autoriser la livraison |
| Surveillance | Nouveaux avis, exploitabilité et alertes fournisseurs | Réévaluer / réduire / retirer |

## Réponse aux vulnérabilités
Identifier versions et produits concernés ; valider accessibilité et exploitabilité ; évaluer l'exposition métier ; identifier versions corrigées ou mesures de réduction ; tester la compatibilité ; déployer via changement maîtrisé ; vérifier ; communiquer le statut ; actualiser SBOM et registres.

## Contrôles des dérogations
Toute dérogation exige un propriétaire produit nommé, une justification, les versions concernées, des mesures compensatoires, une échéance, un plan de surveillance, une approbation et une analyse de l'impact client/réglementaire si nécessaire. Une suppression d'alerte dans un scanner ne vaut pas acceptation du risque.

## Indicateurs
Composants critiques avec propriétaire identifié ; couverture des livraisons par SBOM ; vulnérabilités exploitables non résolues ; ancienneté des corrections ; dérogations proches de l’échéance ; couverture de la provenance des builds ; délai de réponse des fournisseurs.

## Indicateurs
Composants critiques avec propriétaire identifié ; couverture des livraisons par SBOM ; vulnérabilités exploitables non résolues ; ancienneté des corrections ; dérogations proches de l'échéance ; couverture de la provenance des builds ; délai de réponse des fournisseurs.

## Questions d'assurance
Chaque livraison est-elle traçable jusqu'aux sources et entrées de construction ? Les dépendances et licences sont-elles examinées ? Les échecs de scan sont-ils investigués plutôt que masqués ? L'organisation peut-elle identifier rapidement les produits concernés lorsqu'un avis est publié ?
