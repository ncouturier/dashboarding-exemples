"""
Application Shiny avec exemples de Classification.

Visualisation interactive des algorithmes d'apprentissage automatique pour la classification.
"""

import asyncio

import plotly.graph_objects as go
from plotly.offline import get_plotlyjs_version
from shiny import App, reactive, render, ui
from shiny.types import SilentException, SilentOperationInProgressException

from classifiers import get_classifier_names
from pipeline import TILE_HEIGHT, Run, build_decision_boundary, prepare_run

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
    # Supersession : chaque tâche en cours est annulée avant qu'une nouvelle ne soit
    # lancée, ce qui garantit qu'aucun résultat périmé ne peut peindre.
    #
    # Cette annulation empêche l'affichage périmé, pas le calcul périmé : un travail
    # déjà parti en fil d'exécution n'est pas interruptible en Python et va jusqu'à son
    # terme. Sur un grand nombre d'échantillons, où le processus gaussien et le SVM RBF
    # prennent plusieurs secondes, des ajustements rapprochés laissent donc des calculs
    # abandonnés occuper les fils : les tuiles des paramètres courants attendent
    # derrière eux et l'indicateur d'attente persiste après le dernier ajustement.
    #
    # Rendu progressif : obtenu par une tâche étendue par tuile. Shiny rassemble les
    # valeurs de toutes les sorties d'un même cycle dans un unique message de flush ;
    # une sortie qui calcule pendant le cycle fait donc attendre les neuf autres.
    # Une tâche étendue sort du graphe réactif : la sortie rend immédiatement un
    # indicateur d'attente, et l'achèvement de la tâche déclenche un nouveau cycle pour
    # cette seule sortie. Dix tâches produisent dix cycles, donc dix peintures
    # successives. Le calcul étant bloquant pour le processeur, il part en fil
    # d'exécution séparé : sans cela les dix tâches se sérialiseraient sur la boucle
    # d'événements et le serveur cesserait de répondre pendant le calcul.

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

    def indicateur_d_attente(classifier_name: str) -> ui.HTML:
        """
        Construire l'indicateur affiché pendant le calcul d'une tuile.

        Sa hauteur est celle d'une tuile : un indicateur plus court ferait descendre
        toute la grille à chaque résultat qui arrive.

        Args:
            classifier_name: Nom du classificateur en cours de calcul

        Returns:
            Le fragment HTML de l'indicateur
        """
        return ui.HTML(
            f'<div style="height: {TILE_HEIGHT}px; display: flex; '
            'align-items: center; justify-content: center; color: #808495; '
            'border: 1px dashed #d5d6d8; border-radius: 8px;">'
            f"⏳ {classifier_name}</div>"
        )

    def enregistrer_tuile(index: int, classifier_name: str) -> None:
        """
        Déclarer la tâche et la sortie d'une tuile, à position fixe dans la grille.

        Args:
            index: Position de la tuile dans la grille
            classifier_name: Nom du classificateur affiché à cette position
        """

        @reactive.extended_task
        async def calculer(run: Run) -> go.Figure:
            """
            Calculer la tuile hors du graphe réactif et hors de la boucle d'événements.

            La session est passée en argument : une tâche étendue ne doit lire aucune
            valeur réactive, sans quoi elle recréerait la dépendance qu'elle sert à
            rompre.

            Args:
                run: La session de calcul

            Returns:
                La figure de la tuile
            """
            return await asyncio.to_thread(
                build_decision_boundary, run, classifier_name
            )

        @reactive.effect
        def relancer() -> None:
            """Annuler la tâche en cours, puis la relancer sur la session courante."""
            run = session_de_calcul()
            calculer.cancel()
            calculer(run)

        @output(id=f"classifier_{index}")
        @render.ui
        def tuile() -> ui.HTML:
            try:
                figure = calculer.result()
            except SilentOperationInProgressException:
                return indicateur_d_attente(classifier_name)
            except SilentException:
                # Tâche jamais lancée ou annulée : même attente côté utilisateur.
                return indicateur_d_attente(classifier_name)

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
