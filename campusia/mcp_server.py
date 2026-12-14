"""Serveur MCP de CampusIA : expose les supports de cours à tout client MCP
(Claude Desktop, Claude Code, ChatGPT, IDE...).

Lancement (transport stdio) : python -m campusia.mcp_server
"""
from __future__ import annotations

try:  # SDK MCP 2.x : FastMCP a été renommé MCPServer
    from mcp.server.mcpserver import MCPServer as FastMCP
except ModuleNotFoundError:  # SDK MCP 1.x
    from mcp.server.fastmcp import FastMCP

from .rag import KnowledgeBase
from .tools import ToolRegistry

mcp = FastMCP("campusia")
kb = KnowledgeBase()
registry = ToolRegistry(kb)


@mcp.tool()
def rechercher_cours(question: str, k: int = 4) -> str:
    """Recherche des passages pertinents dans les supports de cours."""
    return registry.search_course(question, k)


@mcp.tool()
def calculer_moyenne(notes: list[float], coefficients: list[float]) -> str:
    """Calcule une moyenne pondérée sur 20."""
    return registry.compute_grade(notes, coefficients)


@mcp.resource("cours://liste")
def liste_cours() -> str:
    """Liste des supports de cours indexés."""
    return "\n".join(kb.sources())


@mcp.prompt()
def reviser(theme: str) -> str:
    """Modèle de prompt pour une séance de révision guidée."""
    return (f"Aide-moi à réviser « {theme} ». Utilise rechercher_cours, puis pose-moi "
            "trois questions de difficulté croissante, une à la fois.")


if __name__ == "__main__":
    mcp.run()
