"""Embed catalog rows after importing verified 52 Coffee product data."""
import asyncio
import asyncpg
import google.generativeai as genai
from .config import settings

async def main():
    if not settings.gemini_api_key: raise RuntimeError("Set GEMINI_API_KEY first")
    genai.configure(api_key=settings.gemini_api_key)
    pool=await asyncpg.create_pool(settings.database_url)
    rows=await pool.fetch("SELECT p.id,p.name,p.description,p.process,p.tasting_notes,s.name series FROM products p JOIN series s ON s.id=p.series_id WHERE p.is_active")
    async with pool.acquire() as conn:
        for row in rows:
            text=f"{row['name']} | series: {row['series']} | process: {row['process']} | tasting notes: {', '.join(row['tasting_notes'])} | {row['description'] or ''}"
            emb=genai.embed_content(model="models/text-embedding-004",content=text,task_type="retrieval_document")["embedding"]
            await conn.execute("INSERT INTO coffee_knowledge(product_id,document_chunk,metadata,embedding) VALUES($1,$2,$3,$4::vector)",row['id'],text,{"name":row['name']},"["+",".join(map(str,emb))+"]")
    await pool.close()
if __name__ == "__main__": asyncio.run(main())
