"""
Définitions et fonctions d'entraînement des classificateurs.

Implémente tous les 10 classificateurs de l'exemple de comparaison des classificateurs de scikit-learn
avec les hyperparamètres exacts spécifiés dans le référentiel.
"""

from typing import Any, Dict, List

from sklearn.discriminant_analysis import QuadraticDiscriminantAnalysis
from sklearn.ensemble import AdaBoostClassifier, RandomForestClassifier
from sklearn.gaussian_process import GaussianProcessClassifier
from sklearn.gaussian_process.kernels import RBF
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier


def get_classifiers() -> Dict[str, Any]:
    """
    Obtenir tous les classificateurs avec les hyperparamètres de l'exemple de scikit-learn.

    Returns:
        Dictionnaire associant les noms des classificateurs aux objets classificateurs instanciés
    """
    classifiers: Dict[str, Any] = {
        "Nearest Neighbors": KNeighborsClassifier(n_neighbors=3),
        "Linear SVM": SVC(kernel="linear", C=0.025, random_state=42),
        "RBF SVM": SVC(gamma=2, C=1, random_state=42),
        "Gaussian Process": GaussianProcessClassifier(
            kernel=1.0 * RBF(1.0), random_state=42
        ),
        "Decision Tree": DecisionTreeClassifier(max_depth=5, random_state=42),
        "Random Forest": RandomForestClassifier(
            max_depth=5, n_estimators=10, max_features=1, random_state=42
        ),
        "Neural Net": MLPClassifier(
            alpha=1, max_iter=1000, random_state=42
        ),
        "AdaBoost": AdaBoostClassifier(random_state=42, algorithm="SAMME"),
        "Naive Bayes": GaussianNB(),
        "QDA": QuadraticDiscriminantAnalysis(),
    }
    return classifiers


def get_classifier_names() -> List[str]:
    """
    Obtenir la liste de tous les noms des classificateurs.

    Returns:
        Liste de noms des classificateurs dans l'ordre d'affichage
    """
    return list(get_classifiers().keys())
