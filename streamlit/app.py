"""
Application Streamlit principale pour Exemples de Classification.

Visualisation interactive des algorithmes d'apprentissage automatique pour la classification.
"""

from typing import Any, List

import streamlit as st

from classifiers import get_classifier_names
from pipeline import TILE_HEIGHT, build_decision_boundary, prepare_run

# Configuration de la page
st.set_page_config(
    page_title="Exemples de Classification",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# En-tête
st.title("📊 Exemples de Classification")
st.markdown(
    "Exploration interactive des algorithmes d'apprentissage automatique pour la classification"
)
st.divider()

# Barre latérale avec contrôles
with st.sidebar:
    st.header("⚙️ Configuration du jeu de données")

    # Sélecteur de forme de jeu de données
    dataset_type = st.selectbox(
        "Type de jeu de données",
        options=["moons", "circles", "linear"],
        format_func=lambda x: {
            "moons": "🌙 Lunes",
            "circles": "⭕ Cercles",
            "linear": "📏 Linéairement Séparable",
        }[x],
        key="dataset_selector",
    )

    st.divider()

    # Paramètres du dataset
    st.subheader("Paramètres")

    noise = st.slider(
        "Niveau de Bruit",
        min_value=0.0,
        max_value=1.0,
        value=0.3,
        step=0.05,
        help="Écart-type du bruit Gaussien ajouté aux données",
        key="noise_slider",
    )

    n_samples = st.slider(
        "Nombre d'Échantillons",
        min_value=50,
        max_value=500,
        value=100,
        step=50,
        help="Nombre total d'échantillons à générer",
        key="samples_slider",
    )

    seed = st.number_input(
        "Graine",
        min_value=0,
        max_value=9999,
        value=42,
        step=1,
        help=(
            "Détermine le jeu de données, sa répartition en ensembles et l'ajustement "
            "des sept classificateurs stochastiques. Trois classificateurs sont "
            "déterministes et n'en dépendent pas."
        ),
        key="seed_input",
    )

    st.divider()

    # Carte d'information
    st.info(
        """
**ℹ️ Comment Utiliser**

1. Sélectionnez une forme de jeu de données
2. Ajustez le bruit et le nombre d'échantillons
3. Définissez une graine
4. Les frontières de décision se mettent à jour au fil de vos ajustements
"""
    )


# Mise à jour continue — comment Streamlit s'y prend
#
# Anti-rebond : les widgets de Streamlit n'émettent qu'au relâchement (curseur) ou à
# la validation (champ numérique), et non pendant la manipulation. C'est l'anti-rebond
# natif du framework ; aucun délai explicite n'est nécessaire.
#
# Supersession : toute interaction relance le script depuis le début. Le rendu en
# cours est abandonné et remplacé — la supersession est le modèle d'exécution même de
# Streamlit, pas un mécanisme à ajouter.
#
# Rendu progressif : chaque tuile occupe un emplacement réservé par st.empty(), rempli
# dès que son résultat est disponible.


# max_entries borne le cache : sous mise à jour continue, l'espace des clés est
# immense (3 formes × 21 pas de bruit × 10 tailles × 10 000 graines × 10
# classificateurs) et une figure pèse jusqu'à ~87 Ko. Sans borne, parcourir le champ
# de la graine laisserait des centaines de mégaoctets résidents.
@st.cache_data(show_spinner=False, max_entries=100)
def build_tile(
    dataset_type: str, noise: float, n_samples: int, seed: int, classifier_name: str
) -> Any:
    """
    Construire la tuile d'un classificateur.

    Le cache est posé par tuile : réafficher une configuration déjà vue est immédiat,
    et chaque tuile est calculée indépendamment des neuf autres.

    Args:
        dataset_type: Forme du jeu de données
        noise: Niveau de bruit
        n_samples: Nombre d'échantillons
        seed: Graine
        classifier_name: Nom du classificateur

    Returns:
        Figure Plotly de la tuile
    """
    run = prepare_run(
        dataset_type=dataset_type, noise=noise, n_samples=n_samples, seed=seed
    )
    return build_decision_boundary(run, classifier_name)


# Zone de contenu principal — grille 2x5 à positions fixes
classifier_names = get_classifier_names()

placeholders: List[Any] = []
for row in range(5):
    left_column, right_column = st.columns(2)
    placeholders.append(left_column.empty())
    placeholders.append(right_column.empty())

# Réserver visuellement chaque emplacement avant tout calcul : une tuile en attente
# garde sa place, les suivantes ne remontent pas. La hauteur du réservataire doit
# égaler celle d'une tuile — un bandeau plus court ferait descendre toute la grille à
# chaque tuile qui arrive, soit exactement le décalage que ce mécanisme doit éviter.
for placeholder, name in zip(placeholders, classifier_names):
    placeholder.markdown(
        f"""
<div style="height: {TILE_HEIGHT}px; display: flex; align-items: center;
            justify-content: center; color: #808495;
            border: 1px dashed #d5d6d8; border-radius: 8px;">
  ⏳ {name}
</div>
""",
        unsafe_allow_html=True,
    )

# Remplir chaque emplacement dès que son résultat est prêt
for index, (placeholder, name) in enumerate(zip(placeholders, classifier_names)):
    # La largeur vaut « stretch » par défaut ; use_container_width est déprécié et sa
    # suppression est annoncée depuis fin 2025.
    placeholder.plotly_chart(
        build_tile(dataset_type, noise, n_samples, seed, name),
        key=f"plot_{index}",
    )

# Pied de page
st.divider()
st.markdown(
    """
<p style='text-align: center; color: gray; font-size: 0.9em;'>
    Basé sur l'exemple de
    <a href='https://scikit-learn.org/stable/auto_examples/classification/plot_classifier_comparison.html' target='_blank'>
        comparaison d'algorithmes de classification de scikit-learn
    </a>
    | Construit avec Streamlit & scikit-learn
</p>
""",
    unsafe_allow_html=True,
)
