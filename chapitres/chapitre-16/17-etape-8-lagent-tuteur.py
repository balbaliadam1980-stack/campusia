# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.8 — page 182
# Extrait du fichier campusia/quiz.py de l’application CampusIA (racine du dépôt)

class Question(BaseModel):
    enonce: str = Field(min_length=10)
    choix: list[str] = Field(min_length=4, max_length=4)
    bonne_reponse: int = Field(ge=0, le=3)
    explication: str
    source: str

    @field_validator("choix")
    @classmethod
    def choix_distincts(cls, v: list[str]) -> list[str]:
        if len({c.strip().lower() for c in v}) != 4:
            raise ValueError("les 4 choix doivent être distincts")
        return v
class Quiz(BaseModel):
    questions: list[Question] = Field(min_length=1)

SUBMIT_QUIZ = ToolSpec(name="submit_quiz", description="Enregistre le QCM généré.",
                       parameters=Quiz.model_json_schema())
