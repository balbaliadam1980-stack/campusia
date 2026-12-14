---
name: rapport-hebdomadaire
description: Produit le rapport hebdomadaire d'activité à partir des
  données de la semaine. À utiliser quand l'utilisateur demande le point
  de la semaine, le rapport hebdo, le bilan du lundi ou une comparaison
  avec la semaine précédente.
---
# Rapport hebdomadaire
## Données nécessaires
Le fichier de suivi de la semaine et celui de la semaine précédente.
S'il en manque un, demande-le.

## Format
1. Une phrase de synthèse avec l'indicateur principal et son évolution.
2. Un tableau des indicateurs : valeur, semaine précédente, écart en %.
3. Trois faits marquants.
4. Les points d'alerte (indicateur en baisse de plus de 10 %).
5. Une recommandation pour la semaine suivante.

## Règles
- Tous les calculs avec `scripts/indicateurs.py`, jamais de tête.
- Ne commente que ce que les chiffres permettent d'affirmer.
