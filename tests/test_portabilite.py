"""Portabilité : un quatrième fournisseur, sans modifier la couche métier."""
from types import SimpleNamespace as NS

from campusia.agent import TutorAgent
from campusia.llm import ChatRequest, LLMRouter, Message, ToolCall
from campusia.llm.local_provider import LocalProvider
from campusia.rag import KnowledgeBase
from campusia.tools import ToolRegistry


def _reponse(content=None, tool_calls=None):
    msg = NS(content=content, tool_calls=tool_calls)
    return NS(choices=[NS(message=msg)], usage=NS(prompt_tokens=50, completion_tokens=10))


def test_conversion_messages_local():
    msgs = [Message("user", "q"),
            Message("assistant", "", tool_calls=[ToolCall("t1", "search_course", {"query": "q"})]),
            Message("tool", "r1", tool_call_id="t1")]
    out = LocalProvider._to_messages("s", msgs)
    assert [m["role"] for m in out] == ["system", "user", "assistant", "tool"]
    assert out[2]["tool_calls"][0]["function"]["name"] == "search_course"


def test_agent_inchange_avec_le_fournisseur_local():
    """La boucle d'agent et les outils fonctionnent tels quels avec le nouvel adaptateur."""
    etapes = iter([
        _reponse(tool_calls=[NS(id="c1", function=NS(name="search_course",
                                                      arguments='{"query": "TCP UDP"}'))]),
        _reponse(content="TCP est orienté connexion [reseaux-tcp-ip.md#2]."),
    ])
    client = NS(chat=NS(completions=NS(create=lambda **kw: next(etapes))))
    agent = TutorAgent(LLMRouter([LocalProvider(client=client)], retries=1),
                       ToolRegistry(KnowledgeBase()))
    res = agent.run("Différence entre TCP et UDP ?")
    assert "connexion" in res.answer and res.steps == 2
    assert any(s.startswith("reseaux-tcp-ip.md") for s in res.sources)
