# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.9 — page 183

def test_parsing_reponse_anthropic():
    fake = NS(messages=NS(create=lambda **kw: NS(
        content=[NS(type="text", text="Je cherche."),
                 NS(type="tool_use", id="tu1", name="search_course",
                    input={"query": "TCP"})],
        usage=NS(input_tokens=120, output_tokens=30), stop_reason="tool_use")))
    resp = AnthropicProvider(client=fake).chat(
        ChatRequest(system="s", messages=[Message("user", "TCP ?")]))
    assert resp.tool_calls[0].arguments == {"query": "TCP"}
    assert resp.usage.input_tokens == 120 and resp.model == "claude-sonnet-5-5"
$ pytest -v
tests/test_api.py::test_health PASSED
tests/test_api.py::test_injection_refusee_400 PASSED
tests/test_api.py::test_quiz_finalite_non_autorisee_403 PASSED
...
tests/test_campusia.py::test_agent_utilise_l_outil_et_cite PASSED
tests/test_campusia.py::test_routeur_bascule_sur_le_secours PASSED
tests/test_campusia.py::test_chaque_modele_configure_a_un_tarif PASSED
...
tests/test_sdk_reels.py::test_sdk_anthropic_reel_appel_d_outil PASSED
tests/test_sdk_reels.py::test_sdk_openai_reel_api_responses PASSED
tests/test_tracabilite.py::test_serveur_mcp_reutilise_le_registre_d_outils PASSED
==================== 41 passed in 2.57s ====================
