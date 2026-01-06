"""
Application Streamlit principale pour Exemples de Classification.

Visualisation interactive des algorithmes d'apprentissage automatique pour la classification.
"""

from typing import Any, List

import numpy as np
import plotly.graph_objects as go
import streamlit as st
from sklearn.model_selection import train_test_split

from classifiers import get_classifiers
from datasets import generate_circles, generate_linearly_separable, generate_moons
from visualizations import create_decision_boundary_plot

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
    # Générer le dataset en fonction de la sélection
    if dataset_type == "moons":
        X, y = generate_moons(n_samples=n_samples, noise=noise, random_state=seed)
    elif dataset_type == "circles":
        X, y = generate_circles(
            n_samples=n_samples, noise=noise, factor=0.5, random_state=seed
        )
    else:  # linear
        X, y = generate_linearly_separable(n_samples=n_samples, noise=noise, random_state=seed)

    # Diviser en ensembles d'entraînement et de test (60/40 split comme dans l'exemple de scikit-learn)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.4, random_state=42)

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
                height=350,
                margin=dict(l=40, r=40, t=50, b=40),
                showlegend=False,  # Masquer la légende pour un look plus propre
            )

            figures.append(fig)

        except Exception as e:
            # Si le classificateur échoue, créer une figure d'erreur
            fig = go.Figure()
            fig.add_annotation(
                text=f"{name}<br><br>Erreur: {str(e)}",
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
                height=350,
            )
            figures.append(fig)

    return figures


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
