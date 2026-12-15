# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect                                         | Structure choisie | Opération dominante | Complexité prédite |
| ------------------------------------------------------------- | ----------------- | ------------------- | ------------------ |
| Annuler la dernière modification du panier                    |                   |                     | O(…)               |
| Préparer les commandes dans l'ordre d'arrivée                 |                   |                     | O(…)               |
| Retrouver un produit par sa référence (SKU)                   |                   |                     | O(…)               |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | —                 |                     | O(…)               |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra … unités pour 100 000.

## Résultats des mesures

| n      | Linéaire (ms) | Index (ms) | pop(0) (ms) | popleft (ms) |
| ------ | ------------- | ---------- | ----------- | ------------ |
| 1000   | 0.02065       | 0.00006    | 0.04820     | 0.01400      |
| 10000  | 0.29449       | 0.00006    | 5.02460     | 0.22800      |
| 100000 | 3.24265       | 0.00006    | 649.24940   | 2.96510      |

## Interprétation

Quand n est multiplié par 10 :

- Recherche linéaire : temps multiplié par 14,26 puis 11,01.
- Recherche par index : temps pratiquement constant (x1).
- list.pop(0) : temps multiplié par 104,24 puis 129,21.
- deque.popleft() : temps multiplié par 16,29 puis 13,00.

Les résultats sont globalement conformes aux complexités
théoriques : O(n) pour la recherche linéaire et O(1)
en moyenne pour la recherche par index.

Vider une liste avec pop(0) est lent car chaque suppression
décale tous les éléments restants. La complexité totale
est O(n²).

Avec deque.popleft(), chaque suppression coûte O(1).
La complexité totale pour vider la file est O(n).
