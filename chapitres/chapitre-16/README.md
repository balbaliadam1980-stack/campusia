# Chapitre 16 — Réalisation de CampusIA, pas à pas

Codes sources, prompts et fichiers de configuration du chapitre 16 du livre *L’IA générative moderne avec Claude et les modèles OpenAI* (Dr. Adam Foued BALBALI), dans l’ordre où ils apparaissent.

| Fichier | Section | Page | Remarque |
|---|---|---|---|
| [`01-etape-1-creer-le.sh`](01-etape-1-creer-le.sh) | 16.1 Étape 1 : créer le projet | 173 |  |
| [`02-etape-1-creer-le.requirements.txt`](02-etape-1-creer-le.requirements.txt) | 16.1 Étape 1 : créer le projet | 174 |  |
| [`03-etape-1-creer-le.sh`](03-etape-1-creer-le.sh) | 16.1 Étape 1 : créer le projet | 174 |  |
| [`04-etape-1-creer-le.py`](04-etape-1-creer-le.py) | 16.1 Étape 1 : créer le projet | 174 | extrait de `campusia/config.py` |
| [`05-etape-2-le-modele.py`](05-etape-2-le-modele.py) | 16.2 Étape 2 : le modèle de données neutre | 175 | extrait de `campusia/llm/base.py` |
| [`06-etape-2-le-modele.py`](06-etape-2-le-modele.py) | 16.2 Étape 2 : le modèle de données neutre | 175 | extrait de `campusia/llm/base.py` |
| [`07-etape-3-le-fournisseur.py`](07-etape-3-le-fournisseur.py) | 16.3 Étape 3 : le fournisseur simulé | 176 | extrait de `campusia/llm/mock_provider.py` |
| [`08-etape-4-les-adaptateurs.py`](08-etape-4-les-adaptateurs.py) | 16.4 Étape 4 : les adaptateurs Claude et OpenAI | 177 | extrait de `campusia/llm/anthropic_provider.py` |
| [`09-etape-4-les-adaptateurs.py`](09-etape-4-les-adaptateurs.py) | 16.4 Étape 4 : les adaptateurs Claude et OpenAI | 177 | extrait de `campusia/llm/anthropic_provider.py` |
| [`10-etape-4-les-adaptateurs.py`](10-etape-4-les-adaptateurs.py) | 16.4 Étape 4 : les adaptateurs Claude et OpenAI | 178 | extrait de `campusia/llm/openai_provider.py` |
| [`11-etape-5-le-routeur.py`](11-etape-5-le-routeur.py) | 16.5 Étape 5 : le routeur et le suivi des coûts | 178 | extrait de `campusia/costs.py` |
| [`12-etape-5-le-routeur.py`](12-etape-5-le-routeur.py) | 16.5 Étape 5 : le routeur et le suivi des coûts | 179 | extrait de `campusia/llm/router.py` |
| [`13-etape-6-la-base.py`](13-etape-6-la-base.py) | 16.6 Étape 6 : la base de connaissances | 180 | extrait de `campusia/rag/store.py` |
| [`14-etape-7-les-garde.py`](14-etape-7-les-garde.py) | 16.7 Étape 7 : les garde-fous et les outils | 180 | extrait de `campusia/guardrails.py` |
| [`15-etape-7-les-garde.py`](15-etape-7-les-garde.py) | 16.7 Étape 7 : les garde-fous et les outils | 181 | extrait de `campusia/tools.py` |
| [`16-etape-8-lagent-tuteur.py`](16-etape-8-lagent-tuteur.py) | 16.8 Étape 8 : l’agent tuteur et le générateur de QCM | 181 | extrait de `campusia/agent.py` |
| [`17-etape-8-lagent-tuteur.py`](17-etape-8-lagent-tuteur.py) | 16.8 Étape 8 : l’agent tuteur et le générateur de QCM | 182 | extrait de `campusia/quiz.py` |
| [`18-etape-8-lagent-tuteur.py`](18-etape-8-lagent-tuteur.py) | 16.8 Étape 8 : l’agent tuteur et le générateur de QCM | 182 | extrait de `campusia/quiz.py` |
| [`19-etape-9-les-tests.py`](19-etape-9-les-tests.py) | 16.9 Étape 9 : les tests | 183 | extrait de `tests/test_campusia.py` |
| [`20-etape-9-les-tests.py`](20-etape-9-les-tests.py) | 16.9 Étape 9 : les tests | 183 |  |
| [`21-etape-9-les-tests.py`](21-etape-9-les-tests.py) | 16.9 Étape 9 : les tests | 184 | extrait de `tests/test_sdk_reels.py` |
| [`22-etape-10-lapi-web.py`](22-etape-10-lapi-web.py) | 16.10 Étape 10 : l’API web, l’interface et le serveur MCP | 185 | extrait de `campusia/api.py` |
| [`23-etape-10-lapi-web.sh`](23-etape-10-lapi-web.sh) | 16.10 Étape 10 : l’API web, l’interface et le serveur MCP | 186 |  |
| [`24-etape-10-lapi-web.env`](24-etape-10-lapi-web.env) | 16.10 Étape 10 : l’API web, l’interface et le serveur MCP | 186 |  |
| [`25-etape-10-lapi-web.sh`](25-etape-10-lapi-web.sh) | 16.10 Étape 10 : l’API web, l’interface et le serveur MCP | 186 |  |
| [`26-etape-10-lapi-web.env`](26-etape-10-lapi-web.env) | 16.10 Étape 10 : l’API web, l’interface et le serveur MCP | 187 |  |
| [`27-etape-10-lapi-web.py`](27-etape-10-lapi-web.py) | 16.10 Étape 10 : l’API web, l’interface et le serveur MCP | 187 | extrait de `campusia/gouvernance.py` |

Les fichiers marqués « extrait de » reprennent une partie d’un fichier de l’application CampusIA ; la version complète et exécutable se trouve à la racine du dépôt.
