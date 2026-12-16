"""Gestion de la liste de favoris."""

from soukconnect.produit import ProduitEnStock

TAILLE_MAXIMALE = 50


class ListeFavorisPleine(Exception):  # noqa: N818
    """La liste de favoris a atteint sa taille maximale."""


class ListeFavoris:
    def __init__(self) -> None:
        self._produits: dict[str, ProduitEnStock] = {}

    def ajouter(self, produit: ProduitEnStock) -> bool:
        if produit.sku in self._produits:
            return False

        if len(self._produits) >= TAILLE_MAXIMALE:
            raise ListeFavorisPleine("La liste de favoris est pleine")

        self._produits[produit.sku] = produit
        return True

    def retirer(self, produit: ProduitEnStock) -> None:
        self._produits.pop(produit.sku, None)

    def produits(self) -> list[ProduitEnStock]:
        return list(self._produits.values())

    def __contains__(self, produit: ProduitEnStock) -> bool:
        return produit.sku in self._produits
