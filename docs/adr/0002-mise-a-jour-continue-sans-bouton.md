# Mise à jour continue, sans bouton de validation

Les trois implémentations exigeaient un clic sur « Générer les Visualisations » pour
recalculer. Nous supprimons ce bouton : toute modification d'un paramètre déclenche
le recalcul, absorbé par un anti-rebond, une supersession du calcul en cours et un
rendu progressif des dix vignettes à positions fixes. La réactivité est le point où
les trois solutions de dashboarding diffèrent le plus — la masquer derrière un bouton
revenait à masquer l'objet même de la comparaison.

## Options considérées

- **Conserver le bouton** et corriger les README, qui promettaient déjà à tort une
  mise à jour instantanée. Rejeté pour la raison ci-dessus.
- **Réduire le coût du calcul** — grille plus grossière (`resolution` 0.02 → 0.05,
  soit environ six fois moins de points) ou retrait du processus gaussien. Rejeté :
  la sortie visuelle fait partie du dispositif constant ; l'alléger pour tenir la
  cadence reviendrait à modifier la variable de contrôle.
- **Laisser chaque solution se comporter selon ses défauts natifs**, et faire de
  cette divergence l'observation. Écarté : les trois applications afficheraient alors
  des comportements différents pendant un réglage, ce qu'un lecteur lirait comme un
  défaut plutôt que comme un résultat.

## Conséquences

- Un cycle complet coûte de 274 ms (100 échantillons) à 775 ms (500 échantillons) de
  calcul mesuré, hors construction et transfert des dix figures Plotly, dont les
  tracés de contour portent chacun entre 37 000 et 51 000 valeurs. L'anti-rebond
  borne le nombre de cycles lancés, la supersession borne la durée de vie d'un cycle
  périmé : les deux sont nécessaires.
- Les positions dans la grille sont fixes. Des vignettes qui se réordonneraient au fil
  des résultats rendraient impossible la comparaison d'une capture d'écran à l'autre.
- Chaque implémentation exprime l'anti-rebond, la supersession et le rendu progressif
  avec ses propres mécanismes ; c'est attendu, `app.py` n'étant pas soumis à la
  parité stricte (ADR 0001).
- `shiny/tests/test_app.py` contient un test `test_app_has_generate_button` qui devra
  être inversé, et non simplement supprimé.
