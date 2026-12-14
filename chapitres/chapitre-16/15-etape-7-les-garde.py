# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.7 — page 181
# Extrait du fichier campusia/tools.py de l’application CampusIA (racine du dépôt)

def execute(self, name: str, arguments: dict[str, Any]) -> str:
    fn = self._impl.get(name)
    if fn is None:
        return json.dumps({"erreur": f"outil inconnu : {name}"})
    try:
        return fn(**arguments)
    except (TypeError, ValueError) as exc:
        return json.dumps({"erreur": str(exc)}, ensure_ascii=False)
