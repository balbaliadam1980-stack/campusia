# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 7, section 7.3 — page 71

> Ajoute un point d'accès GET /api/sources qui renvoie la liste des
  supports de cours indexés avec, pour chacun, le nombre de fragments.
  Écris le test correspondant.

● Je vais d'abord examiner la structure de l'API et de la base de
  connaissances.
  Lecture : campusia/api.py, campusia/rag/store.py, tests/...

● Plan :
  1. Ajouter KnowledgeBase.stats() -> dict[str, int]
  2. Ajouter GET /api/sources dans api.py
  3. Ajouter un test unitaire de stats()
  Je procède ?

> Oui.

● Modifications effectuées (3 fichiers).
  Exécution : pytest -q
  17 passed in 0.6s
  Les tests passent. Voulez-vous que je crée un commit ?
