"""
Visualization functions for decision boundaries and classification results.

Creates Plotly figures showing decision boundaries, training data, and test data
for each classifier.
"""

from typing import Any, Tuple

import numpy as np
import plotly.graph_objects as go
from numpy.typing import NDArray
from sklearn.base import BaseEstimator


def create_decision_boundary_plot(
    classifier: BaseEstimator,
    X_train: NDArray[np.float64],
    y_train: NDArray[np.int64],
    X_test: NDArray[np.float64],
    y_test: NDArray[np.int64],
    classifier_name: str,
    resolution: float = 0.02,
) -> go.Figure:
    """
    Create decision boundary visualization for a classifier.

    Args:
        classifier: Trained classifier
        X_train: Training feature matrix
        y_train: Training labels
        X_test: Test feature matrix
        y_test: Test labels
        classifier_name: Name of the classifier for the title
        resolution: Mesh grid resolution for decision boundary

    Returns:
        Plotly Figure object with decision boundary visualization
    """
    # Create mesh grid
    x_min, x_max = X_train[:, 0].min() - 0.5, X_train[:, 0].max() + 0.5
    y_min, y_max = X_train[:, 1].min() - 0.5, X_train[:, 1].max() + 0.5
    xx, yy = np.meshgrid(
        np.arange(x_min, x_max, resolution),
        np.arange(y_min, y_max, resolution),
    )

    # Predict on mesh grid
    Z = classifier.predict(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)

    # Create figure
    fig = go.Figure()

    # Add decision boundary contour
    fig.add_trace(
        go.Contour(
            x=xx[0],
            y=yy[:, 0],
            z=Z,
            colorscale=[[0, "lightblue"], [1, "lightcoral"]],
            showscale=False,
            opacity=0.6,
            hoverinfo="skip",
        )
    )

    # Add training data
    for label in [0, 1]:
        mask = y_train == label
        fig.add_trace(
            go.Scatter(
                x=X_train[mask, 0],
                y=X_train[mask, 1],
                mode="markers",
                name=f"Train {label}",
                marker=dict(
                    size=8,
                    color="blue" if label == 0 else "red",
                    symbol="circle",
                    line=dict(width=1, color="white"),
                ),
            )
        )

    # Add test data
    for label in [0, 1]:
        mask = y_test == label
        fig.add_trace(
            go.Scatter(
                x=X_test[mask, 0],
                y=X_test[mask, 1],
                mode="markers",
                name=f"Test {label}",
                marker=dict(
                    size=10,
                    color="blue" if label == 0 else "red",
                    symbol="x",
                    line=dict(width=2),
                ),
            )
        )

    # Update layout
    fig.update_layout(
        title=classifier_name,
        xaxis_title="Feature 1",
        yaxis_title="Feature 2",
        showlegend=True,
        height=300,
        margin=dict(l=40, r=40, t=40, b=40),
    )

    return fig
