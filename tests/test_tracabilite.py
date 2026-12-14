"""Exigences révélées sans test par la matrice de traçabilité (budget, transparence, MCP)."""
import asyncio
from pathlib import Path

from campusia.costs import tracker
from campusia.llm import ChatRequest, LLMRouter, Message
from campusia.llm.base import Usage
from campusia.llm.mock_provider import MockProvider

RACINE = Path(__file__).resolve().parent.parent


def test_budget_atteint_retrograde_le_niveau_de_modele():
    router = LLMRouter([MockProvider()], retries=1, budget_usd=0.0)
    req = ChatRequest(system="s", messages=[Message("user", "x")], tier="expert")
    router.chat(req)
    assert req.tier == "chat"          # expert -> chat une fois le budget atteint


def test_interface_indique_la_nature_artificielle_du_tuteur():
    html = (RACINE / "static" / "index.html").read_text(encoding="utf-8")
    assert "intelligence artificielle" in html.lower()


def test_serveur_mcp_reutilise_le_registre_d_outils():
    from campusia import mcp_server
    noms = {t.name for t in asyncio.run(mcp_server.mcp.list_tools())}
    assert {"rechercher_cours", "calculer_moyenne"} <= noms
    assert "reseaux-tcp-ip.md" in mcp_server.rechercher_cours("TCP UDP connexion")



def test_image_docker_contient_les_dossiers_lus_a_l_execution():
    """Le registre des cas d'usage est lu à l'exécution : l'image doit le contenir."""
    docker = (RACINE / "Dockerfile").read_text(encoding="utf-8")
    for dossier in ("campusia", "static", "data", "gouvernance"):
        assert f"COPY {dossier} ./{dossier}" in docker, dossier
