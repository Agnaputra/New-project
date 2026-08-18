from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from .config import settings
from .guardrails import ground_output, validate_input
from .rag import rag

@asynccontextmanager
async def lifespan(app: FastAPI):
    try: await rag.connect()
    except Exception: pass # Service stays available for configuration diagnostics.
    yield
    await rag.close()

app=FastAPI(title="52 Coffee Virtual Barista", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=settings.allowed_origins.split(","), allow_credentials=True, allow_methods=["POST"], allow_headers=["*"])
class ChatRequest(BaseModel): message: str = Field(min_length=1, max_length=1000)
@app.get("/health")
async def health(): return {"status":"ok"}
@app.post("/chat")
async def chat(payload: ChatRequest):
    async def stream():
        refusal=validate_input(payload.message)
        if refusal:
            yield refusal; return
        contexts=await rag.retrieve(payload.message)
        answer=ground_output(await rag.answer(payload.message, contexts), contexts)
        # Chunking yields a standard streaming response without exposing provider protocol to the web app.
        for word in answer.split(" "):
            yield word + " "
    return StreamingResponse(stream(), media_type="text/plain")
