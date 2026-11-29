"""Camada de dados com SQLite e SQL puro."""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS mensagens (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    texto     TEXT NOT NULL,
    intencao  TEXT NOT NULL,
    confianca REAL NOT NULL,
    criada_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_mensagens_intencao ON mensagens(intencao);
"""


def conectar(caminho: str = "triagem.db") -> sqlite3.Connection:
    con = sqlite3.connect(caminho, check_same_thread=False)
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    return con


def inserir(con, texto, intencao, confianca) -> int:
    cur = con.execute(
        "INSERT INTO mensagens (texto, intencao, confianca) VALUES (?, ?, ?)",
        (texto, intencao, confianca),
    )
    con.commit()
    return cur.lastrowid


def listar(con, intencao=None, limite=50):
    sql = "SELECT * FROM mensagens"
    params = []
    if intencao:
        sql += " WHERE intencao = ?"
        params.append(intencao)
    sql += " ORDER BY id DESC LIMIT ?"
    params.append(limite)
    return [dict(r) for r in con.execute(sql, params)]


def estatisticas(con):
    sql = """
        SELECT intencao,
               COUNT(*)                AS total,
               ROUND(AVG(confianca),3) AS confianca_media
        FROM mensagens
        GROUP BY intencao
        ORDER BY total DESC
    """
    return [dict(r) for r in con.execute(sql)]
