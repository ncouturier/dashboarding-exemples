"""Tests pour l'application Streamlit principale."""

import sys
from pathlib import Path

import pytest


def _app_source() -> str:
    """Lire le source de l'application, sans l'exécuter.

    Un script Streamlit s'exécute de haut en bas à l'import et exige un contexte
    d'exécution : on inspecte donc son source plutôt que de l'importer.
    """
    return (Path(__file__).parent.parent / "app.py").read_text(encoding="utf-8")


def test_app_imports() -> None:
    """Teste que tous les modules nécessaires peuvent être importés."""
    try:
        import streamlit as st  # noqa: F401

        from classifiers import get_classifiers  # noqa: F401
        from datasets import generate_moons  # noqa: F401
        from pipeline import build_decision_boundary, prepare_run  # noqa: F401
        from visualizations import create_decision_boundary_plot  # noqa: F401
    except ImportError as e:
        pytest.fail(f"Échec de l'import: {e}")


def test_app_na_plus_de_bouton_de_generation() -> None:
    """Teste que le bouton 'Générer' a disparu : la mise à jour est continue."""
    source = _app_source()

    assert "st.button" not in source
    assert "Générer les Visualisations" not in source
    assert "generate_button" not in source


def test_app_reserve_dix_emplacements_fixes() -> None:
    """Teste que la grille réserve un emplacement par classificateur avant calcul."""
    source = _app_source()

    assert "st.empty()" in source
    assert "placeholders" in source


def test_app_a_toutes_les_entrees() -> None:
    """Teste que les quatre entrées sont présentes."""
    source = _app_source()

    for cle in ("dataset_selector", "noise_slider", "samples_slider", "seed_input"):
        assert cle in source, cle


def test_app_utilise_le_vocabulaire_du_glossaire() -> None:
    """Teste que les libellés suivent CONTEXT.md."""
    source = _app_source()

    assert "Type de jeu de données" in source
    assert '"Graine"' in source
    assert "Type de Dataset" not in source
    assert "Seed Aléatoire" not in source


def test_build_tile_rend_une_figure_par_classificateur() -> None:
    """Teste que la construction d'une tuile fonctionne pour les dix classificateurs."""
    import plotly.graph_objects as go

    app_dir = Path(__file__).parent.parent
    sys.path.insert(0, str(app_dir))

    try:
        from classifiers import get_classifier_names
        from pipeline import build_decision_boundary, prepare_run

        run = prepare_run("moons", noise=0.3, n_samples=100, seed=42)
        noms = get_classifier_names()
        assert len(noms) == 10

        for nom in noms:
            assert isinstance(build_decision_boundary(run, nom), go.Figure)
    finally:
        sys.path.pop(0)
