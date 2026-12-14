# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.3 — page 176
# Extrait du fichier campusia/llm/mock_provider.py de l’application CampusIA (racine du dépôt)

def chat(self, request: ChatRequest) -> ChatResponse:
    self.calls += 1
    prompt_text = request.system + " ".join(m.content for m in request.messages)
    usage_in = _estimate_tokens(prompt_text)
    tool_names = {t.name for t in request.tools}
    last = request.messages[-1]

    if request.force_tool == "submit_quiz":
        quiz = self._build_quiz(last.content)
        return self._resp("", [ToolCall("mock-quiz", "submit_quiz", quiz)], usage_in, 200)

    paires = re.findall(r"(\d+(?:[.,]\d+)?)\s*coef\w*\s*(\d+(?:[.,]\d+)?)", last.content)
    if (last.role == "user" and "compute_grade" in tool_names
            and "moyenne" in last.content.lower() and paires):
        notes = [float(n.replace(",", ".")) for n, _ in paires]
        coefs = [float(c.replace(",", ".")) for _, c in paires]
        call = ToolCall(f"mock-{self.calls}", "compute_grade",
                        {"notes": notes, "coefficients": coefs})
        return self._resp("", [call], usage_in, 20)

    if last.role == "user" and "search_course" in tool_names:
        call = ToolCall(f"mock-{self.calls}", "search_course",
                        {"query": last.content, "k": 3})
        return self._resp("", [call], usage_in, 20)

    if last.role == "tool":
        sources = re.findall(r"\[source: ([^\]]+)\]", last.content)
        passages = re.findall(r"\[source: [^\]]+\]\n(.+)", last.content)
        if not passages and "[source" not in last.content and "rreur" not in last.content:
            answer = f"Résultat de l'outil : {last.content}"   # ex. compute_grade
        elif not passages:
            answer = "Je ne trouve pas cette information dans les supports de cours."
        else:
            answer = f"D'après le cours : {passages[0].strip()} [{sources[0]}]"
        return self._resp(answer, [], usage_in, _estimate_tokens(answer))
    ...
