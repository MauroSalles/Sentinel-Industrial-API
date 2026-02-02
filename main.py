from fastapi import FastAPI
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

app = FastAPI()

# Permite que o index.html acesse os dados
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Telemetria(BaseModel):
    id_maquina: str
    temperatura: float = Field(..., ge=-50, le=150)
    pressao: float

# Memória da API
dados_atuais = {"temp": 0, "id": "Aguardando...", "hora": "--:--:--"}

@app.get("/health")
def health():
    return {"status": "operacional", "payload": dados_atuais}

@app.post("/log/sensor")
def log_sensor(t: Telemetria):
    global dados_atuais
    dados_atuais = {
        "temp": t.temperatura,
        "id": t.id_maquina,
        "hora": datetime.now().strftime("%H:%M:%S")
    }
    return {"status": "recebido"}