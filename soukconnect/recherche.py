"""Recherche de produits par index inverse."""

from soukconnect.outils import mots_normalises
from soukconnect.produit import ProduitEnStock

MOTS_IGNORES = {"le", "la", "les", "de", "du", "des",
                "un", "une", "en", "et", "d", "l"}


class IndexTexte:
    def __init__(self) -> None:
        self._index: dict[str, set[str]] = {}
        self._produits: dict[str, ProduitEnStock] = {}

    def indexer(self, produit: ProduitEnStock) -> None:
        self._produits[produit.sku] = produit

        for mot in mots_normalises(produit.nom):
            if mot not in MOTS_IGNORES:
                self._index.setdefault(mot, set()).add(produit.sku)

    def rechercher(self, requete: str) -> list[ProduitEnStock]:
        mots = [
            mot for mot in mots_normalises(requete)
            if mot not in MOTS_IGNORES
        ]

        if not mots:
            return []

        ensembles = [
            self._index.get(mot, set())
            for mot in mots
        ]

        resultats = set.intersection(*ensembles)

        return sorted(
            [self._produits[sku] for sku in resultats],
            key=lambda produit: produit.nom,
        )
