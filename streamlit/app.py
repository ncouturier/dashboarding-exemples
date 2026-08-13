"""
Application Streamlit principale pour Exemples de Classification.

Visualisation interactive des algorithmes d'apprentissage automatique pour la classification.
"""

from typing import Any, List

import streamlit as st

from classifiers import get_classifier_names
from pipeline import build_decision_boundary, prepare_run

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
    st.header("⚙️ Configuration du Dataset")

    # Sélecteur de type de dataset
    dataset_type = st.selectbox(
        "Type de Dataset",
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
        "Seed Aléatoire (pour la reproductibilité)",
        min_value=0,
        max_value=9999,
        value=42,
        step=1,
        help="Définir un seed pour obtenir des résultats reproductibles",
        key="seed_input",
    )

    st.divider()

    # Bouton de génération
    generate_button = st.button(
        "🚀 Générer les Visualisations",
        type="primary",
        use_container_width=True,
    )

    # Carte d'information
    st.info(
        """
**ℹ️ Comment Utiliser**

1. Sélectionnez un type de dataset
2. Ajustez le bruit et le nombre d'échantillons
3. Définissez un seed aléatoire
4. Cliquez sur 'Générer' pour visualiser
"""
    )


# Fonction principale pour générer les visualisations
@st.cache_data
def generate_all_visualizations(
    dataset_type: str, noise: float, n_samples: int, seed: int
) -> List[Any]:
    """
    Générer toutes les visualisations des classificateurs.

    Args:
        dataset_type: Type de dataset ('moons', 'circles', ou 'linear')
        noise: Niveau de bruit
        n_samples: Nombre d'échantillons
        seed: Seed aléatoire

    Returns:
        Liste de figures Plotly
    """
    run = prepare_run(
        dataset_type=dataset_type, noise=noise, n_samples=n_samples, seed=seed
    )
    return [build_decision_boundary(run, name) for name in get_classifier_names()]


# Zone de contenu principal
# Générer les visualisations au clic ou au chargement initial
if generate_button or "figures" not in st.session_state:
    with st.spinner("⏳ Génération des visualisations en cours..."):
        st.session_state["figures"] = generate_all_visualizations(
            dataset_type, noise, n_samples, seed
        )

# Afficher la grille 2x5
if "figures" in st.session_state and st.session_state["figures"]:
    # Créer une grille 2x5 pour afficher les 10 classificateurs
    for i in range(5):
        col1, col2 = st.columns(2)
        with col1:
            st.plotly_chart(
                st.session_state["figures"][i * 2],
                use_container_width=True,
                key=f"plot_{i*2}",
            )
        with col2:
            st.plotly_chart(
                st.session_state["figures"][i * 2 + 1],
                use_container_width=True,
                key=f"plot_{i*2+1}",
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
