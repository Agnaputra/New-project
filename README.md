# 52 Coffee & Roastery

Monorepo for the Next.js storefront and FastAPI RAG service.

## Run the web storefront

```bash
npm install
npm run dev
```

Copy `apps/web/.env.example` to `.env.local` when connecting a real AI service or Midtrans.

## Run the AI service

```bash
cd apps/ai-backend
python -m venv .venv
.venv/Scripts/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Set `DATABASE_URL` to PostgreSQL with pgvector and add `GEMINI_API_KEY`. Run `database/schema.sql` and then `python -m app.seed_knowledge` after adding the real product catalog.
