#!/usr/bin/env bash
#
# Vérifie la parité stricte entre les trois implémentations (ADR 0001).
#
# Les modules non spécifiques à la solution de dashboarding doivent être identiques,
# octet pour octet, dans dash/, shiny/ et streamlit/. C'est ce qui rend la comparaison
# valide : sans cette garantie, une différence observée entre deux applications n'est
# plus imputable à la solution de dashboarding.
#
# Usage : ./check-parity.sh
# Sortie : 0 si tout est identique, 1 sinon.

set -uo pipefail

RACINE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

REFERENCE="dash"
AUTRES=("shiny" "streamlit")

# Fichiers sous parité. Volontairement absents : app.py, tests/test_app.py, Dockerfile,
# docker-compose.yml, start-docker*, pyproject.toml, uv.lock, README.md,
# LAUNCHER_GUIDE.md — leur divergence est attendue.
FICHIERS=(
    "classifiers.py"
    "datasets.py"
    "visualizations.py"
    "pipeline.py"
    "tests/test_classifiers.py"
    "tests/test_datasets.py"
    "tests/test_pipeline.py"
)

ecarts=0

for fichier in "${FICHIERS[@]}"; do
    chemin_reference="$RACINE/$REFERENCE/$fichier"

    if [[ ! -f "$chemin_reference" ]]; then
        echo "MANQUANT  $REFERENCE/$fichier"
        ecarts=$((ecarts + 1))
        continue
    fi

    for implementation in "${AUTRES[@]}"; do
        chemin_autre="$RACINE/$implementation/$fichier"

        if [[ ! -f "$chemin_autre" ]]; then
            echo "MANQUANT  $implementation/$fichier"
            ecarts=$((ecarts + 1))
            continue
        fi

        if ! cmp -s "$chemin_reference" "$chemin_autre"; then
            echo "ÉCART     $fichier — $REFERENCE/ et $implementation/ diffèrent"
            diff -u "$chemin_reference" "$chemin_autre" | sed 's/^/          /'
            ecarts=$((ecarts + 1))
        fi
    done
done

if [[ $ecarts -gt 0 ]]; then
    echo ""
    echo "Parité rompue : $ecarts écart(s). Voir docs/adr/0001-parite-stricte-entre-implementations.md"
    exit 1
fi

echo "Parité vérifiée : ${#FICHIERS[@]} fichiers identiques dans les trois implémentations."
exit 0
