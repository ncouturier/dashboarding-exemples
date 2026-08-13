"""
Application Shiny avec exemples de Classification.

Visualisation interactive des algorithmes d'apprentissage automatique pour la classification.
"""

from plotly.offline import get_plotlyjs_version
from shiny import App, reactive, render, ui

from classifiers import get_classifier_names
from pipeline import Run, build_decision_boundary, prepare_run

# Plotly est chargé une seule fois dans l'en-tête de la page, et non réinjecté par
# chaque tuile. Une tuile qui embarquerait sa propre balise <script> vers le CDN
# exécuterait son appel de tracé avant la fin du chargement de la bibliothèque : au
# premier affichage, les dix emplacements resteraient vides. Le bouton « Générer »
# masquait ce défaut, le second rendu trouvant la bibliothèque déjà chargée.
PLOTLY_CDN = f"https://cdn.plot.ly/plotly-{get_plotlyjs_version()}.min.js"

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
            ui.h4("Configuration du jeu de données", class_="mb-4"),
            # Card 1 : forme du jeu de données
            ui.card(
                ui.card_header("Type de jeu de données", class_="fw-bold mb-2"),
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
                        "Graine",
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
            # Carte d'information
            ui.card(
                ui.card_body(
                    ui.h6("ℹ️ Comment Utiliser", class_="mb-2"),
                    ui.p(
                        "1. Sélectionnez une forme de jeu de données",
                        ui.br(),
                        "2. Ajustez le bruit et le nombre d'échantillons",
                        ui.br(),
                        "3. Définissez une graine",
                        ui.br(),
                        "4. Les frontières de décision se mettent à jour au fil de "
                        "vos ajustements",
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
    ui.head_content(ui.tags.script(src=PLOTLY_CDN)),
    title="Exemples de Classification",
)


# Définir le serveur
def server(input, output, session):
    """
    Logique serveur pour l'application Shiny.

    Gère la réactivité et la génération des visualisations.
    """

    # Mise à jour continue — comment Shiny for Python s'y prend
    #
    # Anti-rebond : reactive.calc ne recalcule qu'une fois par salve d'invalidations,
    # et les curseurs de Shiny n'émettent qu'au relâchement. La session n'est donc
    # préparée qu'une fois par ajustement, pas une fois par valeur intermédiaire.
    #
    # Supersession : le graphe réactif invalide les sorties dès qu'une entrée change.
    # Une sortie invalidée est recalculée et sa version précédente n'est jamais peinte.
    #
    # Rendu progressif : PAS obtenu ici, et c'est un résultat de la comparaison.
    # Les dix sorties sont bien indépendantes — chacune construit sa seule tuile, là où
    # la version précédente faisait attendre à chaque sortie la liste complète des dix
    # figures. Mais Shiny rassemble les valeurs de toutes les sorties d'un même cycle
    # dans un unique message de flush : rien n'est peint tant que la dixième tuile
    # n'est pas calculée. Dash y parvient avec un callback par tuile, Streamlit avec
    # des emplacements réservés ; Shiny demanderait des sorties asynchrones. La
    # découpe par tuile reste nécessaire — elle est le préalable à un rendu progressif
    # — mais elle ne suffit pas.

    @reactive.calc
    def session_de_calcul() -> Run:
        """
        Préparer la session : jeu de données et répartition en ensembles.

        Partagée par les dix tuiles, recalculée une seule fois par ajustement.

        Returns:
            La session de calcul correspondant aux paramètres courants
        """
        return prepare_run(
            dataset_type=input.dataset_selector(),
            noise=input.noise_slider(),
            n_samples=input.samples_slider(),
            seed=input.seed_input(),
        )

    def enregistrer_tuile(index: int, classifier_name: str) -> None:
        """
        Déclarer la sortie d'une tuile, à position fixe dans la grille.

        Args:
            index: Position de la tuile dans la grille
            classifier_name: Nom du classificateur affiché à cette position
        """

        @output(id=f"classifier_{index}")
        @render.ui
        def tuile() -> ui.HTML:
            figure = build_decision_boundary(session_de_calcul(), classifier_name)
            return ui.HTML(
                figure.to_html(
                    include_plotlyjs=False,
                    full_html=False,
                    config={"displayModeBar": False},
                )
            )

    for index, classifier_name in enumerate(get_classifier_names()):
        enregistrer_tuile(index, classifier_name)


# Créer l'application
app = App(app_ui, server)
