# Bases de données relationnelles et SQL

## Le modèle relationnel
Une base de données relationnelle organise les données en tables composées de lignes (tuples) et de colonnes (attributs). La clé primaire identifie de manière unique chaque ligne d'une table. Une clé étrangère référence la clé primaire d'une autre table et matérialise une association entre deux tables.

## Les formes normales
La normalisation réduit la redondance des données. La première forme normale impose des attributs atomiques. La deuxième forme normale impose que chaque attribut non clé dépende de toute la clé primaire. La troisième forme normale interdit les dépendances transitives entre attributs non clés.

## Les requêtes SELECT
L'instruction SELECT permet d'interroger les données. La clause WHERE filtre les lignes, ORDER BY trie le résultat et GROUP BY regroupe les lignes pour appliquer des fonctions d'agrégation comme COUNT, SUM ou AVG. La clause HAVING filtre les groupes après agrégation.

## Les jointures
Une jointure interne (INNER JOIN) ne renvoie que les lignes qui ont une correspondance dans les deux tables. Une jointure externe gauche (LEFT JOIN) renvoie toutes les lignes de la table de gauche, avec des valeurs NULL lorsque la table de droite n'a pas de correspondance.

## Les transactions et les propriétés ACID
Une transaction regroupe plusieurs opérations qui doivent réussir ou échouer ensemble. Les propriétés ACID sont l'atomicité, la cohérence, l'isolation et la durabilité. COMMIT valide une transaction et ROLLBACK l'annule.
