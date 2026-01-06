"""
Application Shiny for Python principale pour Exemples de Classification.

Visualisation interactive des algorithmes d'apprentissage automatique pour la classification.
"""

from typing import Any, List

import plotly.graph_objects as go
from shiny import App, reactive, render, ui
from sklearn.model_selection import train_test_split

from classifiers import get_classifiers
from datasets import generate_circles, generate_linearly_separable, generate_moons
from visualizations import create_decision_boundary_plot

# Définir l'UI
app_ui = ui.page_fluid(
    # En-tête
    ui.row(
        ui.column(
            12,
            ui.h1("Exemples de Classification", class_="text-center mb-2 mt-3"),
            ui.p(
                "Exploration interactive des algorithmes d'apprentissage automatique pour la classification",
                class_="text-center text-muted mb-4",
            ),
        )
    ),
    ui.hr(),
    # Contenu principal: Sidebar + Grille
    ui.row(
        # Sidebar (colonne 3)
        ui.column(
            3,
            ui.h4("Configuration du Dataset", class_="mb-4"),
            # Card 1: Type de dataset
            ui.card(
                ui.card_header("Type de Dataset", class_="fw-bold mb-2"),
                ui.input_select(
                    "dataset_selector",
                    label=None,
                    choices={
                        "moons": "🌙 Lunes",
                        "circles": "⭕ Cercles",
                        "linear": "📏 Linéairement Séparable",
                    },
                    selected="moons",
                ),
                class_="mb-3",
            ),
            # Card 2: Paramètres
            ui.card(
                ui.card_body(
                    ui.p("Niveau de Bruit", class_="fw-bold mb-2"),
                    ui.input_slider(
                        "noise_slider",
                        label=None,
                        min=0.0,
                        max=1.0,
                        value=0.3,
                        step=0.05,
                    ),
                    ui.hr(),
                    ui.p("Nombre d'Échantillons", class_="fw-bold mb-2 mt-3"),
                    ui.input_slider(
                        "samples_slider",
                        label=None,
                        min=50,
                        max=500,
                        value=100,
                        step=50,
                    ),
                    ui.hr(),
                    ui.p(
                        "Seed Aléatoire (pour la reproductibilité)",
                        class_="fw-bold mb-2 mt-3",
                    ),
                    ui.input_numeric(
                        "seed_input",
                        label=None,
                        value=42,
                        min=0,
                        max=9999,
                    ),
                ),
                class_="mb-3",
            ),
            # Bouton Générer
            ui.input_action_button(
                "generate_button",
                "Générer les Visualisations",
                class_="btn btn-primary btn-lg w-100 mb-3",
            ),
            # Carte d'information
            ui.card(
                ui.card_body(
                    ui.h6("ℹ️ Comment Utiliser", class_="mb-2"),
                    ui.p(
                        "1. Sélectionnez un type de dataset",
                        ui.br(),
                        "2. Ajustez le bruit et le nombre d'échantillons",
                        ui.br(),
                        "3. Définissez un seed aléatoire",
                        ui.br(),
                        "4. Cliquez sur 'Générer' pour visualiser",
                        class_="small mb-0",
                    ),
                ),
                class_="bg-light",
            ),
            class_="bg-light p-3",
        ),
        # Grille 2x5 (colonne 9)
        ui.column(
            9,
            ui.row(
                *[
                    ui.column(
                        6,  # 2 colonnes par ligne (Bootstrap: 12/6 = 2)
                        ui.output_ui(f"classifier_{i}"),
                        class_="mb-3",
                    )
                    for i in range(10)
                ],
                class_="g-3",
            ),
        ),
    ),
    # Pied de page
    ui.hr(class_="mt-4"),
    ui.row(
        ui.column(
            12,
            ui.p(
                "Basé sur l'exemple de ",
                ui.a(
                    "comparaison d'algorithmes de classification de scikit-learn",
                    href="https://scikit-learn.org/stable/auto_examples/classification/plot_classifier_comparison.html",
                    target="_blank",
                ),
                " | Construit avec Shiny for Python & scikit-learn",
                class_="text-center text-muted small mb-3",
            ),
        ),
    ),
    # Inclure CSS personnalisé
    ui.include_css("www/styles.css"),
    title="Exemples de Classification",
)


# Définir le serveur
def server(input, output, session):
    """
    Logique serveur pour l'application Shiny.

    Gère la réactivité et la génération des visualisations.
    """

    # Calcul réactif: Générer dataset et entraîner tous les classificateurs
    @reactive.calc
    def trained_classifiers() -> List[go.Figure]:
        """
        Génère le dataset et entraîne tous les classificateurs.

        Returns:
            Liste de figures Plotly
        """
        # Récupérer les paramètres
        dataset_type = input.dataset_selector()
        noise = input.noise_slider()
        n_samples = input.samples_slider()
        seed = input.seed_input()

        # Générer le dataset en fonction de la sélection
        if dataset_type == "moons":
            X, y = generate_moons(n_samples=n_samples, noise=noise, random_state=seed)
        elif dataset_type == "circles":
            X, y = generate_circles(
                n_samples=n_samples, noise=noise, factor=0.5, random_state=seed
            )
        else:  # linear
            X, y = generate_linearly_separable(
                n_samples=n_samples, noise=noise, random_state=seed
            )

        # Diviser en ensembles d'entraînement et de test (60/40 split)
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
                error_fig = go.Figure()
                error_fig.add_annotation(
                    text=f"{name}<br><br>Erreur: {str(e)}",
                    xref="paper",
                    yref="paper",
                    x=0.5,
                    y=0.5,
                    showarrow=False,
                    font=dict(size=12, color="red"),
                )
                error_fig.update_layout(
                    title=name,
                    xaxis=dict(visible=False),
                    yaxis=dict(visible=False),
                    margin=dict(l=20, r=20, t=40, b=20),
                    height=300,
                )
                figures.append(error_fig)

        return figures

    # Créer les renders pour les 10 classificateurs
    @render.ui
    def classifier_0():
        input.generate_button()  # Dépendre du bouton
        figures = trained_classifiers()
        return ui.HTML(figures[0].to_html(include_plotlyjs="cdn", config={"displayModeBar": False}))

    @render.ui
    def classifier_1():
        input.generate_button()
        figures = trained_classifiers()
        return ui.HTML(figures[1].to_html(include_plotlyjs="cdn", config={"displayModeBar": False}))

    @render.ui
    def classifier_2():
        input.generate_button()
        figures = trained_classifiers()
        return ui.HTML(figures[2].to_html(include_plotlyjs="cdn", config={"displayModeBar": False}))

    @render.ui
    def classifier_3():
        input.generate_button()
        figures = trained_classifiers()
        return ui.HTML(figures[3].to_html(include_plotlyjs="cdn", config={"displayModeBar": False}))

    @render.ui
    def classifier_4():
        input.generate_button()
        figures = trained_classifiers()
        return ui.HTML(figures[4].to_html(include_plotlyjs="cdn", config={"displayModeBar": False}))

    @render.ui
    def classifier_5():
        input.generate_button()
        figures = trained_classifiers()
        return ui.HTML(figures[5].to_html(include_plotlyjs="cdn", config={"displayModeBar": False}))

    @render.ui
    def classifier_6():
        input.generate_button()
        figures = trained_classifiers()
        return ui.HTML(figures[6].to_html(include_plotlyjs="cdn", config={"displayModeBar": False}))

    @render.ui
    def classifier_7():
        input.generate_button()
        figures = trained_classifiers()
        return ui.HTML(figures[7].to_html(include_plotlyjs="cdn", config={"displayModeBar": False}))

    @render.ui
    def classifier_8():
        input.generate_button()
        figures = trained_classifiers()
        return ui.HTML(figures[8].to_html(include_plotlyjs="cdn", config={"displayModeBar": False}))

    @render.ui
    def classifier_9():
        input.generate_button()
        figures = trained_classifiers()
        return ui.HTML(figures[9].to_html(include_plotlyjs="cdn", config={"displayModeBar": False}))


# Créer l'application
app = App(app_ui, server)
