# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 12, section 12.11 — page 129

import asyncio
from anthropic import AsyncAnthropic
client = AsyncAnthropic()

async def resumer(texte: str) -> str:
    rep = await client.messages.create(
        model="claude-haiku-5-5", max_tokens=300,
        messages=[{"role": "user", "content": f"Résume en 2 phrases : {texte}"}])
    return rep.content[0].text

async def main(textes):
    return await asyncio.gather(*(resumer(t) for t in textes))
