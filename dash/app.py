"""
Application Dash principale pour Exemples de Classification.

Visualisation interactive des algorithmes d'apprentissage automatique pour la classification.
"""

from typing import Any, List

import dash
import dash_bootstrap_components as dbc
from dash import Input, Output, State, dcc, html

from classifiers import get_classifier_names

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
        html.H4("Configuration du Dataset", className="mb-4"),
        # Sélecteur de type de dataset
        dbc.Card(
            dbc.CardBody(
                [
                    html.Label("Type de Dataset", className="fw-bold mb-2"),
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
                    dcc.Slider(
                        id="noise-slider",
                        min=0.0,
                        max=1.0,
                        step=0.05,
                        value=0.3,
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
                        marks={i: str(i) for i in range(50, 501, 100)},
                        tooltip={"placement": "bottom", "always_visible": True},
                    ),
                    html.Hr(),
                    html.Label("Seed Aléatoire (pour la reproductibilité)", className="fw-bold mb-2 mt-3"),
                    dbc.Input(
                        id="seed-input",
                        type="number",
                        value=42,
                        min=0,
                        max=9999,
                        step=1,
                        className="mb-3",
                    ),
                ]
            ),
            className="mb-3",
        ),
        # Generate Button
        dbc.Button(
            "Générer les Visualisations",
            id="generate-button",
            color="primary",
            size="lg",
            className="w-100 mb-3",
        ),
        # Information Card
        dbc.Card(
            dbc.CardBody(
                [
                    html.H6("ℹ️ Comment Utiliser", className="mb-2"),
                    html.P(
                        [
                            "1. Sélectionnez un type de dataset",
                            html.Br(),
                            "2. Ajustez le bruit et le nombre d'échantillons",
                            html.Br(),
                            "3. Définissez un seed aléatoire",
                            html.Br(),
                            "4. Cliquez sur 'Générer' pour visualiser",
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
        # Loading indicator
        dcc.Loading(
            id="loading",
            type="circle",
            children=[
                # Grid of classifier visualizations (2x5 layout)
                dbc.Row(
                    [
                        dbc.Col(
                            dcc.Graph(
                                id=f"classifier-{i}",
                                config={"displayModeBar": False},
                                style={"height": "350px"},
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


# Callback principal - génère toutes les visualisations
@app.callback(
    [Output(f"classifier-{i}", "figure") for i in range(10)],
    Input("generate-button", "n_clicks"),
    [
        State("dataset-selector", "value"),
        State("noise-slider", "value"),
        State("samples-slider", "value"),
        State("seed-input", "value"),
    ],
    prevent_initial_call=False,
)
def update_classifiers(
    n_clicks: int | None,
    dataset_type: str,
    noise: float,
    n_samples: int,
    seed: int,
) -> List[Any]:
    """
    Met à jour toutes les visualisations des classificateurs en fonction des entrées utilisateur.

    Args:
        n_clicks: Nombre de fois que le bouton 'Générer' a été cliqué
        dataset_type: Type de dataset ('moons', 'circles', ou 'linear')
        noise: Niveau de bruit pour la génération du dataset
        n_samples: Nombre d'échantillons à générer
        seed: Seed aléatoire pour la reproductibilité

    Returns:
        liste de 10 figures Plotly, une pour chaque classificateur
    """
    import numpy as np
    from sklearn.model_selection import train_test_split

    from classifiers import get_classifiers
    from datasets import generate_circles, generate_linearly_separable, generate_moons
    from visualizations import create_decision_boundary_plot

    # Générer le dataset en fonction de la sélection
    if dataset_type == "moons":
        X, y = generate_moons(n_samples=n_samples, noise=noise, random_state=seed)
    elif dataset_type == "circles":
        X, y = generate_circles(
            n_samples=n_samples, noise=noise, factor=0.5, random_state=seed
        )
    else:  # linear
        X, y = generate_linearly_separable(n_samples=n_samples, noise=noise, random_state=seed)

    # Diviser en ensembles d'entraînement et de test (60/40 split suivant l'exemple de scikit-learn)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.4, random_state=42
    )

    # Obtenir tous les classificateurs
    classifiers = get_classifiers()

    # Entraîner chaque classificateur et créer la visualisation
    figures = []
    for name, classifier in classifiers.items():
        try:
            # Entraîner le classificateur
            classifier.fit(X_train, y_train)

            # Créer le graphique de la frontière de décision
            fig = create_decision_boundary_plot(
                classifier=classifier,
                X_train=X_train,
                y_train=y_train,
                X_test=X_test,
                y_test=y_test,
                classifier_name=name,
                resolution=0.02,
            )

            # Mettre à jour le layout pour la cohérence
            fig.update_layout(
                height=300,
                margin=dict(l=40, r=40, t=50, b=40),
                showlegend=False,  # Masquer la légende pour un look plus propre
            )

            figures.append(fig)

        except Exception as e:
            # Si le classificateur échoue, créer une figure d'erreur
            import plotly.graph_objects as go

            fig = go.Figure()
            fig.add_annotation(
                text=f"{name}<br><br>Error: {str(e)}",
                xref="paper",
                yref="paper",
                x=0.5,
                y=0.5,
                showarrow=False,
                font=dict(size=12, color="red"),
            )
            fig.update_layout(
                title=name,
                xaxis=dict(visible=False),
                yaxis=dict(visible=False),
                margin=dict(l=20, r=20, t=40, b=20),
                height=300,
            )
            figures.append(fig)

    return figures


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8050, debug=True)
