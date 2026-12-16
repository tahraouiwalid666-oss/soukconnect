# Grille de revue de code (TP7)

Règle de bienveillance : on commente le code, jamais la personne.
On propose des améliorations constructives.

| Critère    | Questions à se poser                                                              | OK / À revoir | Commentaire                                                       |
| ---------- | --------------------------------------------------------------------------------- | ------------- | ----------------------------------------------------------------- |
| Lisibilité | Noms explicites ? Fonctions courtes ? PEP 8 respecté ?                            | OK            | Ruff validé et noms explicites.                                   |
| Correction | Cas limites traités ? Exceptions métier ? Besoin couvert ?                        | OK            | Les scénarios US-33 et US-34 passent.                             |
| Conception | Une responsabilité par classe ? Couches respectées ? Pas de duplication ?         | À vérifier    | Index inversé pour la recherche et dictionnaire pour les favoris. |
| Sécurité   | Entrées validées ? Aucun secret dans le code ?                                    | À vérifier    | Vérification manuelle nécessaire.                                 |
| Tests      | Un test par scénario Gherkin ? Tests lisibles (AAA) ? CI et Quality Gate vertes ? | OK            | 168 tests réussis, CI et Quality Gate validées.                   |

## Relecture par l'IA (3e relecteur)

- Ce que l'IA a signalé et que nous avions vu : à compléter après comparaison.
- Ce que l'IA a signalé et que nous n'avions pas vu : à compléter.
- Ce que nous avons vu et que l'IA a manqué : à compléter.
- Remarques de l'IA rejetées, et pourquoi : à compléter.
