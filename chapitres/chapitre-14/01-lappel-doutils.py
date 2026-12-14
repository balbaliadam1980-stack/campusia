# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 14, section 14.1 — page 146

COMPUTE_GRADE = ToolSpec(
    name="compute_grade",
    description=("Calcule une moyenne pondérée sur 20. À utiliser dès qu'un "
                "étudiant demande un calcul de moyenne : ne calcule jamais "
                 "de tête."),
    parameters={
        "type": "object",
        "properties": {
            "notes": {"type": "array",
                      "items": {"type": "number", "minimum": 0, "maximum": 20}},
            "coefficients": {"type": "array",
                             "items": {"type": "number", "exclusiveMinimum": 0}},
        },
        "required": ["notes", "coefficients"],
    },
)
