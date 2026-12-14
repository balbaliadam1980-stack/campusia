---
name: nettoyage-donnees
description: Nettoie et normalise un fichier de données tabulaires (CSV,
  Excel). À utiliser quand l'utilisateur veut nettoyer, normaliser,
  dédoublonner ou remettre en forme un export, un fichier mal structuré
  ou des données « en désordre ».
---
# Nettoyage de données

## Étapes
1. Décrire le fichier : colonnes, types, valeurs manquantes.
2. Proposer la liste des transformations et attendre la validation.
3. Appliquer avec `scripts/nettoyer.py` : dates en AAAA-MM-JJ, casse et
   espaces normalisés, colonnes scindées si demandé.
4. Écrire le résultat dans un NOUVEAU fichier ; ne jamais modifier
   l'original.
5. Produire un journal des transformations.

## Règles absolues
- Ne supprime jamais une ligne : signale les doublons et les lignes
  suspectes dans une colonne « À vérifier ».
- Ne devine jamais une valeur manquante.
