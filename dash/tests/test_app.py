"""Tests pour l'application Dash principale."""

import pytest


def test_app_imports() -> None:
    """Teste que tous les modules nécessaires peuvent être importés."""
    try:
        from app import app  # noqa: F401

        from classifiers import get_classifiers  # noqa: F401
        from datasets import generate_moons  # noqa: F401
        from pipeline import build_decision_boundary, prepare_run  # noqa: F401
        from visualizations import create_decision_boundary_plot  # noqa: F401
    except ImportError as e:
        pytest.fail(f"Échec de l'import: {e}")


def test_app_a_le_titre() -> None:
    """Teste que l'application porte le titre attendu."""
    from app import app

    assert app.title == "Exemples de Classification"


def test_app_na_plus_de_bouton_de_generation() -> None:
    """Teste que le bouton 'Générer' a disparu : la mise à jour est continue."""
    from app import app

    layout = str(app.layout)
    assert "generate-button" not in layout
    assert "Générer les Visualisations" not in layout


def test_app_a_toutes_les_entrees() -> None:
    """Teste que les quatre entrées sont présentes."""
    from app import app

    layout = str(app.layout)
    for identifiant in (
        "dataset-selector",
        "noise-slider",
        "samples-slider",
        "seed-input",
    ):
        assert identifiant in layout, identifiant


def test_app_a_dix_emplacements_de_tuiles() -> None:
    """Teste que la grille comporte un emplacement par classificateur."""
    from app import app

    layout = str(app.layout)
    for index in range(10):
        assert f"classifier-{index}" in layout


def test_app_un_callback_par_tuile() -> None:
    """Teste le rendu progressif : une tuile par callback, pas dix sorties groupées."""
    from app import app

    assert len(app.callback_map) == 10

    for sortie in app.callback_map:
        assert "classifier-" in sortie
        # Une seule sortie par callback : sinon les dix tuiles arriveraient ensemble.
        assert ".." not in sortie, f"{sortie} regroupe plusieurs sorties"


def test_app_callbacks_declenches_par_les_parametres() -> None:
    """Teste que les tuiles dépendent des paramètres, et non d'un bouton."""
    from app import app

    for definition in app.callback_map.values():
        entrees = {entree["id"] for entree in definition["inputs"]}
        assert entrees == {
            "dataset-selector",
            "noise-slider",
            "samples-slider",
            "seed-input",
        }


def test_app_utilise_le_vocabulaire_du_glossaire() -> None:
    """Teste que les libellés suivent CONTEXT.md."""
    from app import app

    layout = str(app.layout)
    assert "Type de jeu de données" in layout
    assert "Graine" in layout
    assert "Type de Dataset" not in layout
    assert "Seed Aléatoire" not in layout


def test_app_anti_rebond_sur_les_entrees() -> None:
    """Teste que l'anti-rebond natif de Dash est activé sur les entrées."""
    from app import app

    layout = str(app.layout)
    assert "updatemode='mouseup'" in layout or 'updatemode="mouseup"' in layout
    assert "debounce=True" in layout
