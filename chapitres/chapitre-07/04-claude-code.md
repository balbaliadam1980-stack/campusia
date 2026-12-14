# CampusIA — instructions pour l'agent

## Commandes
- Tests : `pytest -q` (doivent tous passer avant tout commit)
- Lancer l'API : `uvicorn campusia.api:app --reload`
- Évaluations : `python -m evals.run_evals`

## Conventions
- Python 3.12, annotations de type partout, docstrings en français.
- Aucune dépendance nouvelle sans justification dans la PR.
- Les noms de modèles ne sont JAMAIS codés en dur : passer par config.py.

## Architecture
- campusia/llm/ : abstraction des fournisseurs. Tout nouveau
  fournisseur implémente l'interface LLMProvider (base.py).
- Les tests ne doivent faire aucun appel réseau : utiliser MockProvider.
