import os
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from ai_signals import generate_ai_signal
from po_bridge import get_po_chart

load_dotenv()

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/healthz")
async def healthz():
    return JSONResponse({"ok": True})

@app.get("/api/signal")
async def api_signal():
    signal = generate_ai_signal()
    return JSONResponse(signal)

@app.get("/api/pocket/chart")
async def api_chart():
    data = await get_po_chart()
    return JSONResponse({"chart": data})
