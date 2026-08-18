import asyncpg
import google.generativeai as genai
from .config import settings

class CoffeeRAG:
    def __init__(self): self.pool: asyncpg.Pool | None = None
    async def connect(self): self.pool = await asyncpg.create_pool(settings.database_url, min_size=1, max_size=5)
    async def close(self):
        if self.pool: await self.pool.close()
    async def retrieve(self, question: str) -> list[str]:
        if not self.pool or not settings.gemini_api_key: return []
        genai.configure(api_key=settings.gemini_api_key)
        embedding = genai.embed_content(model="models/text-embedding-004", content=question, task_type="retrieval_query")["embedding"]
        vector = "[" + ",".join(map(str, embedding)) + "]"
        rows = await self.pool.fetch("SELECT document_chunk FROM coffee_knowledge ORDER BY embedding <=> $1::vector LIMIT 4", vector)
        return [row["document_chunk"] for row in rows]
    async def answer(self, question: str, contexts: list[str]) -> str:
        if not settings.gemini_api_key: return "I’m connected but still waiting for my Gemini key. Once configured, I can recommend products from the catalog."
        genai.configure(api_key=settings.gemini_api_key)
        prompt = f"""You are the friendly Virtual Barista for 52 Coffee & Roastery in Malang. Answer only using the catalog context below. Never invent availability, price, origin, or product names. If information is missing, say so. Be concise and warm.\n\nCATALOG CONTEXT:\n{chr(10).join(contexts)}\n\nCUSTOMER: {question}"""
        return genai.GenerativeModel(settings.gemini_model).generate_content(prompt).text

rag = CoffeeRAG()
