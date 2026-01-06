"""Tests pour les fonctions de classificateurs."""

import pytest
from sklearn.base import BaseEstimator

from classifiers import get_classifier_names, get_classifiers


def test_get_classifiers_returns_dict() -> None:
    """Teste que get_classifiers renvoie un dictionnaire."""
    classifiers = get_classifiers()
    assert isinstance(classifiers, dict)


def test_get_classifiers_count() -> None:
    """Teste que get_classifiers renvoie exactement 10 classificateurs."""
    classifiers = get_classifiers()
    assert len(classifiers) == 10


def test_get_classifiers_all_estimators() -> None:
    """Teste que tous les classificateurs sont des estimateurs de scikit-learn."""
    classifiers = get_classifiers()
    for name, clf in classifiers.items():
        assert isinstance(clf, BaseEstimator), f"{name} is not a BaseEstimator"


def test_get_classifier_names_count() -> None:
    """Teste que get_classifier_names renvoie 10 noms."""
    names = get_classifier_names()
    assert len(names) == 10


def test_get_classifier_names_match_classifiers() -> None:
    """Teste que les noms des classificateurs correspondent aux clés du dictionnaire des classificateurs."""
    names = get_classifier_names()
    classifiers = get_classifiers()
    assert set(names) == set(classifiers.keys())
