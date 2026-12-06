# Alimenta+

Aplicação em Streamlit com API em FastAPI que reúne notícias e dados sobre segurança alimentar e organizações que atuam no tema, e gera resumos com um modelo de linguagem (LLM).

## O que tem no projeto

| Pasta / arquivo | Para que serve |
|---|---|
| `app.py` e `pages/` | Telas do aplicativo (Início, Organizações, Dados IBGE, API e LLM, Painel) |
| `api/main.py` | API em FastAPI |
| `alimenta/` | Código de apoio: coleta de notícias, cliente da API, preparo para o LLM e urgência |
| `Data/` | Bases de dados (`noticias.csv`, `resumos_alimenta_mais.csv`) |
| `Docs/` | Documentação (Project Charter, Data Summary Report, escolha do modelo) |

## Retrato da base de dados (atualizado após a última coleta)

Números de `Data/noticias.csv` conferidos depois da última coleta:

| Item | Valor |
|---|---|
| Notícias coletadas | **96** |
| Estados presentes | **11** |

> Os valores antigos do Data Summary Report (31 notícias e 3 estados) eram de uma coleta anterior e foram substituídos. Sempre que coletar notícias de novo, atualize esta tabela e o relatório em `Docs/DataReport/data_summary_report.md`.

## Como rodar

1. Crie e ative o ambiente virtual e instale as dependências:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Inicie a API (em um terminal):

```powershell
uvicorn api.main:app --reload
```

3. Inicie o aplicativo (em outro terminal):

```powershell
streamlit run app.py
```

## Atenção: a primeira geração de resumo pode dar erro de tempo

Na **primeira vez** que um resumo é gerado, o modelo precisa ser baixado e carregado na memória. Isso pode passar dos **180 segundos** que a API espera, e a requisição acaba falhando por tempo esgotado (timeout).

**Como evitar:** antes de gerar o primeiro resumo, chame o endpoint `/modelo/carregar` para o modelo ser baixado e carregado com antecedência. Com a API rodando, abra `http://127.0.0.1:8000/docs`, procure `/modelo/carregar`, clique em **Try it out** e depois em **Execute**. Espere terminar (pode demorar alguns minutos na primeira vez). Depois disso, as gerações seguintes são rápidas.

## Prints do aplicativo

### Painel

### Painel

![Painel do Alimenta+ (parte 1)](Docs/prints/painel1.png)

![Painel do Alimenta+ (parte 2)](Docs/prints/painel2.png)

### Exemplo de resumo gerado

![Resumo gerado pelo Alimenta+](Docs/prints/resumo_gerado.png)

## Documentação

- [Project Charter](Docs/Project/project_charter.md)
- [Data Summary Report](Docs/DataReport/data_summary_report.md)
- [Escolha do modelo](Docs/LLM/escolha_do_modelo.md)
