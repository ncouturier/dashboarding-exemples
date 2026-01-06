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


def test_app_has_generate_button() -> None:
    """Teste que l'application a un bouton 'Générer'."""
    from app import app_ui

    assert "generate_button" in str(app_ui)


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
