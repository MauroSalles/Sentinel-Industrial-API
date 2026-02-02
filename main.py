from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
from typing import Dict, Union

app = FastAPI(
    title="Sentinel Industrial API",
    description="API de monitoramento de telemetria industrial em tempo real",
    version="1.0.0",
    contact={
        "name": "Projeto Univesp",
        "email": "contato@example.com"
    }
)

# Configuração CORS para permitir acesso do dashboard
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especifique domínios permitidos
    allow_methods=["*"],
    allow_headers=["*"],
)

class Telemetria(BaseModel):
    """Modelo de dados de telemetria industrial"""
    id_maquina: str = Field(
        ..., 
        min_length=3, 
        max_length=50,
        description="Identificador único da máquina",
        examples=["UNIVESP-LORENA-01"]
    )
    temperatura: float = Field(
        ..., 
        ge=-50, 
        le=150,
        description="Temperatura em graus Celsius"
    )
    pressao: float = Field(
        ..., 
        ge=0, 
        le=200,
        description="Pressão em kPa"
    )

class StatusResponse(BaseModel):
    """Resposta do endpoint de saúde"""
    status: str
    payload: Dict[str, Union[str, float]]

# Armazenamento em memória dos dados atuais
dados_atuais: Dict[str, Union[str, float]] = {
    "temp": 0, 
    "id": "Aguardando...", 
    "hora": "--:--:--"
}

@app.get("/", tags=["Info"])
def root():
    """Endpoint raiz com informações da API"""
    return {
        "message": "Sentinel Industrial API - Monitoramento em Tempo Real",
        "version": "1.0.0",
        "projeto": "Univesp - Engenharia de Computação",
        "endpoints": {
            "health": "/health",
            "log_sensor": "/log/sensor",
            "docs": "/docs",
            "redoc": "/redoc"
        }
    }

@app.get("/health", response_model=StatusResponse, tags=["Monitoramento"])
def health():
    """Verifica o status operacional e retorna dados atuais do sistema"""
    return {"status": "operacional", "payload": dados_atuais}

@app.post("/log/sensor", tags=["Telemetria"])
def log_sensor(t: Telemetria):
    """
    Registra dados de telemetria de sensores industriais
    
    - **id_maquina**: Identificador único da máquina
    - **temperatura**: Temperatura em °C (range: -50 a 150)
    - **pressao**: Pressão em kPa (range: 0 a 200)
    """
    global dados_atuais
    
    # Determina status baseado na temperatura
    status_alerta = "ALERTA" if t.temperatura > 100 else "normal"
    
    dados_atuais = {
        "temp": t.temperatura,
        "id": t.id_maquina,
        "hora": datetime.now().strftime("%H:%M:%S"),
        "pressao": t.pressao,
        "status": status_alerta
    }
    
    return {
        "status": "recebido",
        "timestamp": datetime.now().isoformat(),
        "alerta": status_alerta,
        "dados": {
            "maquina": t.id_maquina,
            "temperatura": t.temperatura
        }
    }