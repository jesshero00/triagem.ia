"""API REST de triagem inteligente de mensagens."""
import os

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

from . import db, modelo
from .seguranca import mascarar_pii

app = FastAPI(title="Triagem IA", version="1.0.0")
con = db.conectar(os.getenv("TRIAGEM_DB", "triagem.db"))
pipe = modelo.treinar()


class MensagemIn(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    texto: str = Field(min_length=3, max_length=500)


@app.get("/saude")
def saude():
    return {"status": "ok"}


@app.post("/mensagens", status_code=201)
def classificar(msg: MensagemIn):
    texto = mascarar_pii(msg.texto)
    intencao, confianca = modelo.prever(pipe, texto)
    if confianca < 0.25:
        intencao = "indefinido"
    id_ = db.inserir(con, texto, intencao, confianca)
    return {"id": id_, "texto": texto, "intencao": intencao,
            "confianca": round(confianca, 3)}


@app.get("/mensagens")
def listar(intencao: str | None = None, limite: int = 50):
    if limite < 1 or limite > 200:
        raise HTTPException(422, "limite deve estar entre 1 e 200")
    return db.listar(con, intencao, limite)


@app.get("/estatisticas")
def estatisticas():
    return db.estatisticas(con)
