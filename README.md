# CampusIA

Assistant pédagogique multi-fournisseurs (Claude + OpenAI) : tuteur RAG qui cite
ses sources, générateur de QCM validés, serveur MCP, banc d'évaluation.

Application fil rouge du livre *IA générative moderne avec Claude et les modèles
OpenAI* — Dr. Adam Foued BALBALI.

## Démarrage rapide

```bash
python -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env          # puis renseignez vos clés
pytest -q                     # 41 tests hors ligne (fournisseur simulé, SDK réels interceptés)
uvicorn campusia.api:app --reload
# Ouvrez http://localhost:8000
```

Sans clé d'API, lancez avec `CAMPUSIA_PROVIDER=mock` : tout fonctionne en mode simulé.

## Structure

```
campusia/
  config.py            configuration (variables d'environnement)
  llm/                 couche d'abstraction des fournisseurs
    base.py            messages, outils, réponses neutres
    anthropic_provider.py, openai_provider.py, local_provider.py, mock_provider.py
    router.py          repli automatique, nouvelles tentatives, budget
  rag/                 découpage, index BM25, base de connaissances
  tools.py             outils exposés au modèle
  agent.py             boucle d'agent
  quiz.py              QCM structurés et validés (Pydantic)
  guardrails.py        données personnelles, injections de prompt
  costs.py             suivi des coûts
  gouvernance.py       registre des cas d'usage, finalités, journal
  api.py               API FastAPI
  mcp_server.py        serveur MCP
static/index.html      interface web
data/cours/            supports de cours (Markdown, texte, PDF)
evals/                 jeu de référence et banc d'évaluation
gouvernance/          fiches de cas d'usage (registre.json)
tests/                 tests (unitaires, API, contrat avec les SDK réels)
```

## Commandes utiles

| Commande | Rôle |
|---|---|
| `python -m evals.run_evals` | évaluer la recherche et les réponses |
| `python -m campusia.mcp_server` | lancer le serveur MCP (stdio) |
| `docker compose up --build` | déployer en conteneur |

## Versions vérifiées (décembre 2026)

Suite complète (41 tests) vérifiée avec Python 3.13, anthropic 2.20, openai 3.66,
mcp 2.3, fastapi 0.167, pydantic 2.13. Le serveur MCP fonctionne avec les SDK
MCP 1.x et 2.x (classe `FastMCP` renommée `MCPServer` en 2.x).
