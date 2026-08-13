# Parité stricte entre les implémentations

Ce dépôt compare trois solutions de dashboarding sur une tâche identique : la
comparaison n'a de sens que si la solution de dashboarding est la seule variable.
Nous imposons donc que `classifiers.py`, `datasets.py`, `visualizations.py`,
`pipeline.py` et les tests qui les couvrent (`tests/test_classifiers.py`,
`tests/test_datasets.py`, `tests/test_pipeline.py`) soient identiques octet pour octet
dans `dash/`, `shiny/` et `streamlit/`, vérifié par `check-parity.sh` à la racine,
exécutable localement et appelé par l'intégration continue. `app.py`,
`tests/test_app.py` et l'outillage Docker sont au contraire censés diverger : ce sont
eux, l'objet de la comparaison.

## Options considérées

- **Paquet partagé** — un module commun importé par les trois applications. Rejeté :
  chaque implémentation doit rester copiable telle quelle comme point de départ d'un
  nouveau projet, ce qu'une dépendance interne empêche.
- **Parité sémantique** — même comportement, formulations libres. Rejeté parce que
  non vérifiable : c'est exactement le régime sous lequel `dash/` a dérivé sans que
  personne ne s'en aperçoive (libellés d'axes en anglais dans une interface
  française, import mort, docstring non traduite).
- **Aucune règle** — trois exemples indépendants. Rejeté : une différence observée
  entre deux applications ne serait alors plus attribuable à la solution de
  dashboarding, ce qui rend la comparaison trompeuse plutôt que simplement informelle.

## Conséquences

- Toute correction sur un module sous parité est une modification à effectuer trois
  fois, ou elle ne passe pas la vérification.
- La version de référence est celle de `shiny/` et `streamlit/`, identiques entre
  elles ; `dash/` doit s'y aligner.
- Tout élément devant rester identique entre les trois applications doit être placé
  dans un module sous parité. C'est pourquoi le pipeline de calcul, autrefois triplé
  dans les trois `app.py`, a été extrait dans `pipeline.py` — et pourquoi le **score**
  sera calculé et positionné par le socle, et non par chaque `app.py` : ces derniers ne
  sont pas couverts par la vérification.
- `pipeline.py` ne doit importer aucune bibliothèque de dashboarding. Cette contrainte
  est ce qui garantit qu'il puisse rester identique partout.
- La géométrie d'une tuile entre de ce fait dans le dispositif constant. L'extraction a
  révélé que Streamlit imposait une hauteur de 350 pixels là où Dash et Shiny
  imposaient 300 : la valeur retenue est **300**, celle des deux tiers et celle que le
  module de visualisation applique déjà de lui-même. Les tuiles de Streamlit sont donc
  plus courtes de 50 pixels qu'auparavant. Une hauteur qui diffère entre implémentations
  fausserait la comparaison visuelle.
