# Triagem IA

API REST em Python que **classifica mensagens de clientes por intenção** (financeiro, suporte técnico, vendas, cancelamento, feedback), **mascara dados pessoais** (CPF, e-mail, telefone) e **guarda tudo em SQL** para análise.

## Tecnologias
Python · FastAPI · scikit-learn (TF-IDF + Regressão Logística) · SQLite/SQL · pytest · Git/GitHub

## Como rodar
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Abra http://127.0.0.1:8000/docs para testar pela interface interativa.

## Endpoints
| Método | Rota | Descrição |
|---|---|---|
| GET | `/saude` | Verifica se a API está no ar |
| POST | `/mensagens` | Classifica e salva uma mensagem |
| GET | `/mensagens?intencao=vendas` | Lista mensagens (filtro opcional) |
| GET | `/estatisticas` | Total e confiança média por intenção (SQL com GROUP BY) |

Exemplo:
```bash
curl -X POST http://127.0.0.1:8000/mensagens \
  -H "Content-Type: application/json" \
  -d '{"texto":"Quero cancelar meu plano, meu CPF é 123.456.789-09"}'
```

## Testes
```bash
pytest -q
```

## Próximos passos
- Trocar o modelo por um LLM via API e comparar acurácia
- Dockerfile e GitHub Actions para rodar os testes a cada push
- Painel de estatísticas
