# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 14, section 14.4 — page 151

import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions
async def main():
    options = ClaudeAgentOptions(
        system_prompt="Tu es un assistant qui prépare des fiches de révision.",
        allowed_tools=["Read", "Write", "Grep"],
    )
    async for message in query(
        prompt="Lis les fichiers de data/cours et produis une fiche de "
               "révision Markdown par cours dans le dossier fiches/.",
        options=options,
    ):
        print(message)

asyncio.run(main())
