# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Annexe B, section B.2 — page 280

python -m venv .venv
# Windows (PowerShell) :
.venv\Scripts\Activate.ps1
# macOS / Linux :
source .venv/bin/activate

pip install -r requirements.txt
pytest -q                          # doit afficher : 41 passed
