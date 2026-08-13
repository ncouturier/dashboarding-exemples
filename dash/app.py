"""
Application Dash principale pour Exemples de Classification.

Visualisation interactive des algorithmes d'apprentissage automatique pour la classification.
"""

from typing import Any

import dash
import dash_bootstrap_components as dbc
from dash import Input, Output, dcc, html

from classifiers import get_classifier_names
from pipeline import build_decision_boundary, prepare_run

# Initialiser l'application Dash
app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    title="Exemples de Classification",
)

# Obtenir les noms des classificateurs pour la grille
classifier_names = get_classifier_names()

# Barre latérale avec contrôles
sidebar = dbc.Col(
    [
        html.H4("Configuration du jeu de données", className="mb-4"),
        # Sélecteur de forme de jeu de données
        dbc.Card(
            dbc.CardBody(
                [
                    html.Label("Type de jeu de données", className="fw-bold mb-2"),
                    dcc.Dropdown(
                        id="dataset-selector",
                        options=[  # type: ignore[arg-type]
                            {"label": "🌙 Lunes", "value": "moons"},
                            {"label": "⭕ Cercles", "value": "circles"},
                            {"label": "📏 Linéairement Séparable", "value": "linear"},
                        ],
                        value="moons",
                        clearable=False,
                        className="mb-3",
                    ),
                ]
            ),
            className="mb-3",
        ),
        # Dataset Parameters
        dbc.Card(
            dbc.CardBody(
                [
                    html.Label("Niveau de Bruit", className="fw-bold mb-2"),
                    # updatemode="mouseup" : le curseur n'émet qu'au relâchement, pas
                    # pendant le glissement. C'est l'anti-rebond natif de Dash.
                    dcc.Slider(
                        id="noise-slider",
                        min=0.0,
                        max=1.0,
                        step=0.05,
                        value=0.3,
                        updatemode="mouseup",
                        marks={i / 10: f"{i/10:.1f}" for i in range(0, 11, 2)},
                        tooltip={"placement": "bottom", "always_visible": True},
                    ),
                    html.Hr(),
                    html.Label("Nombre d'Échantillons", className="fw-bold mb-2 mt-3"),
                    dcc.Slider(
                        id="samples-slider",
                        min=50,
                        max=500,
                        step=50,
                        value=100,
                        updatemode="mouseup",
                        marks={i: str(i) for i in range(50, 501, 100)},
                        tooltip={"placement": "bottom", "always_visible": True},
                    ),
                    html.Hr(),
                    html.Label("Graine", className="fw-bold mb-2 mt-3"),
                    # debounce=True : le champ n'émet qu'à la validation ou à la perte
                    # du focus, pas à chaque frappe. C'est l'anti-rebond natif de Dash
                    # pour une entrée textuelle.
                    dbc.Input(
                        id="seed-input",
                        type="number",
                        value=42,
                        min=0,
                        max=9999,
                        step=1,
                        debounce=True,
                        className="mb-3",
                    ),
                ]
            ),
            className="mb-3",
        ),
        # Information Card
        dbc.Card(
            dbc.CardBody(
                [
                    html.H6("ℹ️ Comment Utiliser", className="mb-2"),
                    html.P(
                        [
                            "1. Sélectionnez une forme de jeu de données",
                            html.Br(),
                            "2. Ajustez le bruit et le nombre d'échantillons",
                            html.Br(),
                            "3. Définissez une graine",
                            html.Br(),
                            "4. Les frontières de décision se mettent à jour au fil "
                            "de vos ajustements",
                        ],
                        className="small mb-0",
                    ),
                ]
            ),
            color="light",
        ),
    ],
    width=3,
    className="bg-light p-3",
)

# Main content area with classifier grid
main_content = dbc.Col(
    [
        # Grille 2x5 à positions fixes. Chaque tuile a son propre indicateur de
        # chargement : elle s'affiche dès que son résultat arrive, sans attendre les
        # neuf autres, et sans jamais quitter son emplacement.
        dbc.Row(
            [
                dbc.Col(
                    dcc.Loading(
                        id=f"loading-{i}",
                        type="circle",
                        children=dcc.Graph(
                            id=f"classifier-{i}",
                            config={"displayModeBar": False},
                            style={"height": "350px"},
                        ),
                    ),
                    width=6,
                    lg=6,
                    className="mb-3",
                )
                for i in range(10)
            ],
            className="g-3",
        ),
    ],
    width=9,
)

# Define the layout
app.layout = dbc.Container(
    [
        # Header
        dbc.Row(
            dbc.Col(
                [
                    html.H1("Exemples de Classification", className="text-center mb-2 mt-3"),
                    html.P(
                        "Exploration interactive des algorithmes d'apprentissage automatique pour la classification",
                        className="text-center text-muted mb-4",
                    ),
                ],
                width=12,
            )
        ),
        html.Hr(),
        # Contenu principal: Barre latérale + Grille
        dbc.Row(
            [sidebar, main_content],
            className="g-0",
        ),
        # Pied de page
        html.Hr(className="mt-4"),
        dbc.Row(
            dbc.Col(
                html.P(
                    [
                        "Basé sur l'exemple de ",
                        html.A(
                            "comparaison d'algorithmes de classification de scikit-learn",
                            href="https://scikit-learn.org/stable/auto_examples/classification/plot_classifier_comparison.html",
                            target="_blank",
                        ),
                        " | Construit avec Dash & scikit-learn",
                    ],
                    className="text-center text-muted small mb-3",
                ),
                width=12,
            )
        ),
    ],
    fluid=True,
    className="px-4",
)


# Mise à jour continue — comment Dash s'y prend
#
# Anti-rebond : porté par les composants eux-mêmes — updatemode="mouseup" sur les
# curseurs, debounce=True sur le champ de la graine. Aucun délai à gérer côté serveur.
#
# Supersession : Dash numérote ses requêtes de callback et ignore la réponse d'une
# requête périmée lorsqu'une plus récente est partie. Un calcul devenu caduc ne peut
# donc pas peindre.
#
# Rendu progressif : un callback par tuile plutôt qu'un callback à dix sorties. Chaque
# réponse arrive indépendamment et peint sa tuile, sans attendre les neuf autres.


def _register_tile_callback(index: int, classifier_name: str) -> None:
    """
    Déclarer le callback de la tuile d'un classificateur.

    Args:
        index: Position de la tuile dans la grille, fixe
        classifier_name: Nom du classificateur affiché à cette position
    """

    @app.callback(
        Output(f"classifier-{index}", "figure"),
        Input("dataset-selector", "value"),
        Input("noise-slider", "value"),
        Input("samples-slider", "value"),
        Input("seed-input", "value"),
        prevent_initial_call=False,
    )
    def update_tile(
        dataset_type: str, noise: float, n_samples: int, seed: int
    ) -> Any:
        """Recalculer cette tuile à chaque modification d'un paramètre."""
        run = prepare_run(
            dataset_type=dataset_type, noise=noise, n_samples=n_samples, seed=seed
        )
        return build_decision_boundary(run, classifier_name)


for tile_index, tile_name in enumerate(classifier_names):
    _register_tile_callback(tile_index, tile_name)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8050, debug=True)
