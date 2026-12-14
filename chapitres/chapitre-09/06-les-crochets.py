# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 9, section 9.3 — page 100

# .claude/hooks/proteger.py
import json, sys

action = json.load(sys.stdin)
chemin = action.get("tool_input", {}).get("file_path", "")
if chemin.endswith(".env") or "/migrations/" in chemin:
    print(f"Modification interdite : {chemin}", file=sys.stderr)
    sys.exit(2)
