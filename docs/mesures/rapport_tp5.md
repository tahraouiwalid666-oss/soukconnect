# Rapport de mesures · TP5

Binôme : aladdin ait jana · Date : 16/12/2026 · Machine : processeur ………, mémoire ……… Go, Python 3.…

## 1. Prédictions (écrites AVANT de lancer le script, IA éteinte)

| Opération                                        | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
| ------------------------------------------------ | ------------------ | -------------------------------------------------------- |
| Filtre linéaire d'une fourchette de prix         | O(…)               | … unités                                                 |
| Recherche dans l'arbre binaire (prix aléatoires) | O(…)               | … unités                                                 |
| Liste triée + bisect                             | O(…)               | … unités                                                 |
| Construction de l'arbre avec des prix déjà triés | O(…)               | doubler n multiplie le temps par …                       |

## 2. Mesures

Collez ici le tableau affiché par `python -m mesures.bench_tp5` (médiane de 5 séries).

| n       | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
| ------- | ------------------ | ------------- | ---------- | ----------- |
| 1 000   | 23                 | 0.0483        | 0.0017     | 0.0005      |
| 10 000  | 30                 | 0.4826        | 0.0019     | 0.0008      |
| 100 000 | 39                 | 5.6752        | 0.0021     | 0.0016      |

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation (trois phrases au minimum)

La recherche linéaire devient environ 117,5 fois plus lente
lorsque n passe de 1 000 à 100 000.

La recherche dans l'arbre augmente seulement de 1,24 fois,
tandis que la recherche avec bisect augmente de 3,2 fois.

Ces résultats sont globalement cohérents avec les complexités
théoriques. Les écarts peuvent être expliqués par les constantes,
le cache du processeur et le coût des comparaisons de Decimal.

Pour rechercher les produits entre 100 et 300 DH, je recommande
un arbre binaire de recherche, à condition qu'il reste équilibré.

1. Prédiction et mesure concordent-elles pour chaque structure ? Citez les rapports de temps mesurés.
2. Quels écarts constatez-vous (constantes, cache, ramasse-miettes, coût des `Decimal`) et comment les expliquez-vous ?
3. Quelle structure recommandez-vous pour l'écran « produits entre 100 et 300 DH » de SoukConnect, et à quelle condition (équilibrage de l'arbre) ?
