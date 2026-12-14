# CampusIA — instructions pour l'agent

## Commandes
- Tests : `pytest -q` (doivent tous passer avant tout commit)
- Lancer l'API : `uvicorn campusia.api:app --reload`
- Évaluations : `python -m evals.run_evals`

## Conventions
- Python 3.12, annotations de type partout, docstrings en français.
- Aucune dépendance nouvelle sans justification dans la demande de fusion.
- Les noms de modèles ne sont jamais codés en dur : passer par config.py.

## Architecture
- campusia/llm/ : abstraction des fournisseurs. Tout nouveau fournisseur
  implémente l'interface LLMProvider (base.py).
- Les tests ne font aucun appel réseau : utiliser MockProvider.

## Pièges connus
- costs.py ne doit pas importer campusia.llm à l'exécution (import circulaire) :
  utiliser TYPE_CHECKING.
- Le SDK Anthropic 2.x utilise httpx2 (et non httpx) pour un client HTTP personnalisé.
