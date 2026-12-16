# Sprint collaboratif — TP7

## Objectif du sprint

Implémenter la recherche par mots-clés et la liste de favoris
dans SoukConnect, en respectant les critères d'acceptation
et les règles de qualité du projet.

## Backlog du sprint

| US    | Titre                   | Points | Développeur | Relecteur binôme | Relecteur croisé | Branche                 | PR  | État      |
| ----- | ----------------------- | ------ | ----------- | ---------------- | ---------------- | ----------------------- | --- | --------- |
| US-33 | Recherche par mots-clés | 3      | Walid       | À confirmer      | À compléter      | feature/us-33-recherche | #7  | Fusionnée |
| US-34 | Liste de favoris        | 1      | Walid       | DevBox81         | À compléter      | feature/us-34-favoris   | #8  | Fusionnée |

## Definition of Done

Tests verts (un par scénario) · lint propre · CI verte ·
Quality Gate réussie · revue approuvée par deux relecteurs ·
IA.md à jour.

Résultat des tests finaux : 168 tests réussis.

## Daily (5 minutes, à mi-séance)

| Membre   | Hier / depuis le début       | Aujourd'hui / d'ici la fin | Blocage                |
| -------- | ---------------------------- | -------------------------- | ---------------------- |
| Walid    | Développement US-33 et US-34 | Tests et documentation     | Erreurs Ruff corrigées |
| DevBox81 | Revue de code US-34          | Approbation et fusion      | Aucun blocage signalé  |

## Rétrospective

| Commencer                           | Arrêter                                           | Continuer                                   |
| ----------------------------------- | ------------------------------------------------- | ------------------------------------------- |
| Vérifier Ruff avant chaque push     | Pousser du code sans vérifier le lint             | Utiliser les tests automatisés              |
| Écrire les tests dès le début       | Attendre la CI pour détecter les erreurs de style | Travailler avec des branches séparées       |
| Améliorer les commentaires de revue | Fusionner sans revue préalable                    | Protéger main et utiliser les Pull Requests |

Indicateur DORA du sprint : nombre de fusions sur `main` pendant la séance = 3.
