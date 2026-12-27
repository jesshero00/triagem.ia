# Registro de testes

Data: 26/12/2026

Execução automatizada feita com apoio de IA, em uma cópia do repositório.

| ID | Cenário | Antes da correção | Depois da correção |

| CT01 | API no ar | Passou | Passou |
| CT02 | Cancelamento | Passou | Passou |
| CT03 | Suporte | Passou | Passou |
| CT04 | Máscara | Passou | Passou |
| CT05 | Filtro de vendas | Passou | Passou |
| CT06 | Texto curto | Passou | Passou |
| CT07 | CPF com espaços | Falhou | Passou |
| CT08 | Celular | Falhou | Passou |
| CT09 | Só espaços | Falhou | Passou |
| CT10 | Sem sentido | Falhou | Passou |

## Falhas antes da correção

| ID | O que aconteceu |

| CT07 | O CPF com espaços foi salvo sem máscara. |
| CT08 | O celular foi mascarado como CPF. |
| CT09 | A mensagem só com espaços foi aceita. |
| CT10 | O texto sem sentido foi classificado como suporte técnico. |

## Observação
No CT04 a máscara funciona, mas a mensagem é classificada como cancelamento, o que não faz sentido.

## Limitações conhecidas
- Número de 10 dígitos pode ser confundido com telefone.
- O modelo não entende negação.
- A base de treino é muito pequena.

## Uso de IA
Usei IA para revisar o projeto, sugerir correções e executar estes testes.
