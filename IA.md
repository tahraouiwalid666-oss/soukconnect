# Journal IA

Règle d'or : je dois pouvoir expliquer chaque ligne que je commite.
Une entrée par usage en zone orange (et par usage notable en zone verte).

| Date       | TP  | Outil                        | Prompt (résumé)                                                                | Gardé                                                                | Modifié ou rejeté, et pourquoi                                                                                                                          | Vérifié par                    |
| ---------- | --- | ---------------------------- | ------------------------------------------------------------------------------ | -------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ |
| 2026-09-15 | TP1 | Assistant de l'établissement | Explique la différence entre git add et git commit.                            | L'explication des zones                                              | Rien : confirmée par le chapitre 2 de Pro Git.                                                                                                          | Lecture de la doc              |
| 2026-12-14 | TP3 | ChatGPT                      | Modélise les produits et les paiements de SoukConnect en Python orienté objet. | Analyse des classes et des paiements                                 | Héritage trop profond, prix en float, utilisation de isinstance et manque d'encapsulation. Préférer Decimal, le polymorphisme et une hiérarchie simple. |                                |
| 2026-12-16 | TP7 | ChatGPT                      | Corriger la couverture du bus d'événements et des fonctions de normalisation.  | Tests unitaires supplémentaires.                                     | Ajout de tests sans diminuer le seuil de couverture.                                                                                                    | Pytest et SonarCloud           |
| 2026-12-16 | TP7 | ChatGPT                      | Implémenter la recherche par mots-clés US-33.                                  | Index inversé, intersection des ensembles et normalisation du texte. | Correction des erreurs Ruff avant la fusion.                                                                                                            | Tests d'acceptation et CI      |
| 2026-12-16 | TP7 | ChatGPT                      | Implémenter la liste de favoris US-34.                                         | Dictionnaire, contrôle des doublons et limite de 50 produits.        | Conservation du nom ListeFavorisPleine demandé par le sujet avec une exception locale à la règle Ruff N818.                                             | Pytest, Ruff et SonarCloud     |
| 2026-12-16 | TP7 | ChatGPT                      | Aide à la documentation et au bilan du sprint.                                 | Structure du bilan et calcul de l'indicateur DORA.                   | Les informations non confirmées restent à compléter.                                                                                                    | Historique Git et résultats CI |

## TP6 - Couverture initiale

- Nombre de tests réussis : 132
- Couverture initiale : 92.63 %
- Seuil minimum : 80 %
- Résultat : seuil atteint.

## TP7 - Sprint collaboratif

- US-33 : Recherche par mots-clés.
- US-34 : Liste de favoris.
- Nombre de tests US-33 : 4.
- Nombre de tests US-34 : 3.
- Nombre total de tests réussis : 168.
- CI Python 3.12 : réussie.
- CI Python 3.15 : réussie.
- Quality Gate SonarCloud : réussie.
- Nombre de fusions pendant le sprint : 3.
- Protection de la branche main : active.
