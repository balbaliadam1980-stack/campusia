"""Contrat avec les SDK officiels réels (sans réseau) : on intercepte la requête HTTP
envoyée par le SDK et on renvoie une réponse au format documenté de l'API."""
import json

import httpx
import pytest

from campusia.llm import ChatRequest, Message
from campusia.llm.base import ToolSpec

OUTIL = ToolSpec("search_course", "Recherche dans les cours",
                 {"type": "object", "properties": {"query": {"type": "string"}},
                  "required": ["query"]})


def _client_http(reponse: dict, capture: list, mod=httpx):
    """Client HTTP simulé ; le SDK Anthropic 2.x exige httpx2, le SDK OpenAI httpx."""
    def handler(request):
        capture.append((request.url.path, json.loads(request.content)))
        return mod.Response(200, json=reponse)
    return mod.Client(transport=mod.MockTransport(handler))


def test_sdk_anthropic_reel_appel_d_outil():
    anthropic = pytest.importorskip("anthropic")
    from campusia.llm.anthropic_provider import AnthropicProvider
    capture = []
    rep = {"id": "msg_1", "type": "message", "role": "assistant", "model": "claude-sonnet-5-5",
           "content": [{"type": "tool_use", "id": "tu_1", "name": "search_course",
                        "input": {"query": "TCP"}}],
           "stop_reason": "tool_use", "stop_sequence": None,
           "usage": {"input_tokens": 120, "output_tokens": 15}}
    try:
        import httpx2 as mod
    except ImportError:  # SDK Anthropic 1.x
        mod = httpx
    client = anthropic.Anthropic(api_key="test", http_client=_client_http(rep, capture, mod))
    out = AnthropicProvider(client=client).chat(
        ChatRequest(system="Tu es tuteur.", messages=[Message("user", "TCP ?")], tools=[OUTIL]))
    chemin, corps = capture[0]
    assert chemin.endswith("/v1/messages") and corps["system"] == "Tu es tuteur."
    assert corps["tools"][0]["input_schema"]["required"] == ["query"]
    assert out.tool_calls[0].arguments == {"query": "TCP"} and out.usage.input_tokens == 120


def test_sdk_openai_reel_api_responses():
    openai = pytest.importorskip("openai")
    from campusia.llm.openai_provider import OpenAIProvider
    capture = []
    rep = {"id": "resp_1", "object": "response", "created_at": 0, "model": "gpt-6.2-sol",
           "status": "completed", "parallel_tool_calls": True, "tool_choice": "auto",
           "tools": [], "output": [{"type": "function_call", "id": "fc_1", "call_id": "call_1",
                                    "name": "search_course", "arguments": "{\"query\": \"TCP\"}",
                                    "status": "completed"}],
           "usage": {"input_tokens": 90, "output_tokens": 12, "total_tokens": 102,
                     "input_tokens_details": {"cached_tokens": 0},
                     "output_tokens_details": {"reasoning_tokens": 0}}}
    client = openai.OpenAI(api_key="test", http_client=_client_http(rep, capture))
    out = OpenAIProvider(client=client).chat(
        ChatRequest(system="Tu es tuteur.", messages=[Message("user", "TCP ?")], tools=[OUTIL]))
    chemin, corps = capture[0]
    assert chemin.endswith("/responses") and corps["instructions"] == "Tu es tuteur."
    assert corps["tools"][0]["type"] == "function"
    assert out.tool_calls[0].id == "call_1" and out.usage.output_tokens == 12


def test_sdk_openai_reel_chat_completions_pour_serveur_local():
    openai = pytest.importorskip("openai")
    from campusia.llm.local_provider import LocalProvider
    capture = []
    rep = {"id": "c1", "object": "chat.completion", "created": 0, "model": "modele-local",
           "choices": [{"index": 0, "finish_reason": "stop",
                        "message": {"role": "assistant", "content": "TCP est orienté connexion."}}],
           "usage": {"prompt_tokens": 50, "completion_tokens": 7, "total_tokens": 57}}
    client = openai.OpenAI(api_key="x", base_url="http://localhost:8000/v1",
                           http_client=_client_http(rep, capture))
    out = LocalProvider(client=client).chat(
        ChatRequest(system="Tu es tuteur.", messages=[Message("user", "TCP ?")]))
    chemin, corps = capture[0]
    assert chemin.endswith("/chat/completions") and corps["messages"][0]["role"] == "system"
    assert out.text.startswith("TCP") and out.usage.input_tokens == 50
