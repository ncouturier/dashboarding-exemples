"""Tests pour l'application Shiny principale."""

import pytest


def test_app_imports() -> None:
    """Teste que tous les modules nécessaires peuvent être importés."""
    try:
        from app import app, app_ui, server
        from classifiers import get_classifiers
        from datasets import generate_moons
        from visualizations import create_decision_boundary_plot

        assert True
    except ImportError as e:
        pytest.fail(f"Échec de l'import: {e}")


def test_app_ui_contains_title() -> None:
    """Teste que l'UI contient le titre de l'application."""
    from app import app_ui

    assert "Exemples de Classification" in str(app_ui)


def test_app_na_plus_de_bouton_de_generation() -> None:
    """Teste que le bouton 'Générer' a disparu : la mise à jour est continue.

    Inversion volontaire de test_app_has_generate_button : la disparition du bouton
    doit rester vérifiée, pas simplement cesser de l'être.
    """
    from app import app_ui

    interface = str(app_ui)
    assert "generate_button" not in interface
    assert "Générer les Visualisations" not in interface


def test_app_utilise_le_vocabulaire_du_glossaire() -> None:
    """Teste que les libellés suivent CONTEXT.md."""
    from app import app_ui

    interface = str(app_ui)
    assert "Type de jeu de données" in interface
    assert "Graine" in interface
    assert "Type de Dataset" not in interface
    assert "Seed Aléatoire" not in interface


def test_app_construit_chaque_tuile_independamment() -> None:
    """Teste que le calcul partagé s'arrête à la session, pas aux dix figures.

    Chaque sortie ne construit que sa propre tuile. Cela ne suffit pas à obtenir un
    rendu progressif — Shiny regroupe les valeurs de toutes les sorties d'un cycle
    dans un seul message — mais c'en est le préalable, et cela évite que chaque
    sortie recalcule les dix figures.
    """
    from pathlib import Path

    source = (Path(__file__).parent.parent / "app.py").read_text(encoding="utf-8")

    assert "def session_de_calcul() -> Run:" in source
    assert "build_decision_boundary(session_de_calcul(), classifier_name)" in source
    assert "trained_classifiers" not in source


def test_app_has_all_inputs() -> None:
    """Teste que tous les inputs sont présents."""
    from app import app_ui

    ui_str = str(app_ui)
    assert "dataset_selector" in ui_str
    assert "noise_slider" in ui_str
    assert "samples_slider" in ui_str
    assert "seed_input" in ui_str


def test_app_has_all_classifier_outputs() -> None:
    """Teste que tous les outputs pour les 10 classificateurs sont présents."""
    from app import app_ui

    ui_str = str(app_ui)
    for i in range(10):
        assert f"classifier_{i}" in ui_str
