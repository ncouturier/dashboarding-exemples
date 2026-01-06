"""Tests pour l'application Streamlit principale."""

import pytest

# Note: Les tests Streamlit nécessitent streamlit.testing.v1 qui n'est disponible
# que dans Streamlit >= 1.18.0. Ces tests sont des exemples de base.


def test_app_imports() -> None:
    """Teste que tous les modules nécessaires peuvent être importés."""
    try:
        import streamlit as st
        from classifiers import get_classifiers
        from datasets import generate_moons
        from visualizations import create_decision_boundary_plot

        assert True
    except ImportError as e:
        pytest.fail(f"Échec de l'import: {e}")


def test_generate_all_visualizations() -> None:
    """Teste que la fonction generate_all_visualizations peut être exécutée."""
    # Import de la fonction depuis app.py
    import sys
    from pathlib import Path

    # Ajouter le répertoire parent au path pour importer app.py
    app_dir = Path(__file__).parent.parent
    sys.path.insert(0, str(app_dir))

    try:
        from app import generate_all_visualizations

        # Tester avec des paramètres par défaut
        figures = generate_all_visualizations(
            dataset_type="moons", noise=0.3, n_samples=100, seed=42
        )

        # Vérifier que 10 figures sont retournées (une pour chaque classificateur)
        assert len(figures) == 10

        # Vérifier que toutes les figures sont des objets Plotly
        import plotly.graph_objects as go

        for fig in figures:
            assert isinstance(fig, go.Figure)

    except Exception as e:
        pytest.fail(f"Échec de l'exécution de generate_all_visualizations: {e}")
    finally:
        sys.path.pop(0)


def test_generate_all_visualizations_circles() -> None:
    """Teste la génération avec le dataset circles."""
    import sys
    from pathlib import Path

    app_dir = Path(__file__).parent.parent
    sys.path.insert(0, str(app_dir))

    try:
        from app import generate_all_visualizations

        figures = generate_all_visualizations(
            dataset_type="circles", noise=0.2, n_samples=150, seed=123
        )

        assert len(figures) == 10

    except Exception as e:
        pytest.fail(f"Échec avec dataset circles: {e}")
    finally:
        sys.path.pop(0)


def test_generate_all_visualizations_linear() -> None:
    """Teste la génération avec le dataset linéairement séparable."""
    import sys
    from pathlib import Path

    app_dir = Path(__file__).parent.parent
    sys.path.insert(0, str(app_dir))

    try:
        from app import generate_all_visualizations

        figures = generate_all_visualizations(
            dataset_type="linear", noise=0.1, n_samples=200, seed=456
        )

        assert len(figures) == 10

    except Exception as e:
        pytest.fail(f"Échec avec dataset linear: {e}")
    finally:
        sys.path.pop(0)
