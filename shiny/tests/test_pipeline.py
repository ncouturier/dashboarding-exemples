"""Tests du socle de calcul partagé."""

from typing import Any, Dict

import numpy as np
import plotly.graph_objects as go
import pytest

from classifiers import get_classifier_names
from pipeline import build_decision_boundary, prepare_run


def test_prepare_run_est_deterministe() -> None:
    """Teste que deux appels à paramètres égaux donnent les mêmes données."""
    premier = prepare_run("moons", noise=0.3, n_samples=100, seed=42)
    second = prepare_run("moons", noise=0.3, n_samples=100, seed=42)

    np.testing.assert_array_equal(premier.X_train, second.X_train)
    np.testing.assert_array_equal(premier.y_train, second.y_train)
    np.testing.assert_array_equal(premier.X_test, second.X_test)
    np.testing.assert_array_equal(premier.y_test, second.y_test)


def test_prepare_run_respecte_la_proportion() -> None:
    """Teste que la répartition suit la proportion 60/40."""
    for n_samples in (100, 200, 300):
        run = prepare_run("moons", noise=0.3, n_samples=n_samples, seed=42)
        assert len(run.X_test) == int(n_samples * 0.4)
        assert len(run.X_train) == n_samples - int(n_samples * 0.4)


@pytest.mark.parametrize("dataset_type", ["moons", "circles", "linear"])
def test_prepare_run_accepte_les_trois_formes(dataset_type: str) -> None:
    """Teste que les trois formes de jeu de données produisent des données valides."""
    run = prepare_run(dataset_type, noise=0.3, n_samples=100, seed=42)

    assert run.X_train.shape[1] == 2
    assert run.X_test.shape[1] == 2
    assert set(np.unique(run.y_train)) <= {0, 1}
    assert len(run.X_train) == len(run.y_train)
    assert len(run.X_test) == len(run.y_test)


def test_prepare_run_refuse_une_forme_inconnue() -> None:
    """Teste qu'un type de jeu de données inconnu échoue explicitement."""
    with pytest.raises(ValueError):
        prepare_run("inexistant", noise=0.3, n_samples=100, seed=42)


def test_build_decision_boundary_rend_une_tuile_par_classificateur() -> None:
    """Teste qu'une figure est produite pour chacun des dix classificateurs."""
    run = prepare_run("moons", noise=0.3, n_samples=100, seed=42)
    noms = get_classifier_names()

    assert len(noms) == 10
    for nom in noms:
        figure = build_decision_boundary(run, nom)
        assert isinstance(figure, go.Figure)
        assert figure.layout.title.text == nom


def test_build_decision_boundary_refuse_un_nom_inconnu() -> None:
    """Teste qu'un nom de classificateur inconnu échoue explicitement."""
    run = prepare_run("moons", noise=0.3, n_samples=100, seed=42)

    with pytest.raises(ValueError):
        build_decision_boundary(run, "Classificateur Imaginaire")


def test_build_decision_boundary_est_deterministe() -> None:
    """Teste que deux appels à paramètres égaux produisent la même figure."""
    run = prepare_run("moons", noise=0.3, n_samples=100, seed=42)

    premier = build_decision_boundary(run, "Decision Tree")
    second = build_decision_boundary(run, "Decision Tree")

    assert premier.to_json() == second.to_json()


def test_build_decision_boundary_rend_une_tuile_de_repli(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Teste qu'un classificateur qui échoue produit une tuile de repli."""

    class ClassificateurDefaillant:
        """Classificateur qui lève une exception à l'ajustement."""

        def fit(self, X: Any, y: Any) -> None:
            raise RuntimeError("ajustement impossible")

    import pipeline

    def get_classifiers_defaillants() -> Dict[str, Any]:
        return {"Decision Tree": ClassificateurDefaillant()}

    monkeypatch.setattr(pipeline, "get_classifiers", get_classifiers_defaillants)

    run = prepare_run("moons", noise=0.3, n_samples=100, seed=42)
    figure = build_decision_boundary(run, "Decision Tree")

    assert isinstance(figure, go.Figure)
    assert figure.layout.title.text == "Decision Tree"
    assert "ajustement impossible" in figure.layout.annotations[0].text
