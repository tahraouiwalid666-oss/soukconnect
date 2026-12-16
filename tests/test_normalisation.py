"""Tests des fonctions de normalisation du texte."""

from soukconnect.outils import mots_normalises, sans_accents


def test_sans_accents():
    assert sans_accents("Théière en cuivre") == "Theiere en cuivre"


def test_sans_accents_texte_simple():
    assert sans_accents("Argan") == "Argan"


def test_sans_accents_texte_vide():
    assert sans_accents("") == ""


def test_mots_normalises():
    assert mots_normalises("L'Huile d'Argan") == [
        "l", "huile", "d", "argan"
    ]


def test_mots_normalises_majuscules():
    assert mots_normalises("THÉIÈRE EN CUIVRE") == [
        "theiere", "en", "cuivre"
    ]


def test_mots_normalises_texte_vide():
    assert mots_normalises("") == []
