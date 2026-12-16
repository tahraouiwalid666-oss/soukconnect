"""Tests du bus d'événements."""

from soukconnect.evenements import Evenements


def test_publier_evenement():
    bus = Evenements()
    resultats = []

    bus.abonner("stock_bas", resultats.append)
    bus.publier("stock_bas", 2)

    assert resultats == [2]


def test_plusieurs_abonnes():
    bus = Evenements()
    premier = []
    deuxieme = []

    bus.abonner("stock_bas", premier.append)
    bus.abonner("stock_bas", deuxieme.append)
    bus.publier("stock_bas", 3)

    assert premier == [3]
    assert deuxieme == [3]


def test_evenement_sans_abonne():
    bus = Evenements()
    resultats = []

    bus.abonner("stock_bas", resultats.append)
    bus.publier("inconnu", 5)

    assert resultats == []
