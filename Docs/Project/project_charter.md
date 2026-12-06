# Project Charter — Alimenta+

## 1. Contexto e Problema de Negócio
No Brasil, uma grande quantidade de alimentos é perdida ou desperdiçada, enquanto muitas pessoas ainda enfrentam dificuldade alimentar. Um dos fatores desse problema é a falta de informação e organização entre quem possui excedentes e as organizações que realizam as doações.

**Problema de negócio:** falta de uma ferramenta que cruze dados de excedentes de alimentos com informações de vulnerabilidade alimentar, ajudando a identificar onde as doações são mais necessárias e facilitando sua redistribuição antes que os alimentos sejam perdidos.

## 2. Objetivo Geral
Desenvolver um dashboard interativo, apoiado em coleta de dados via APIs/web scraping e em um LLM, que ajude organizações sociais, poder público e varejo a identificar oportunidades de doação e redistribuição de alimentos, priorizando regiões com maior insegurança alimentar.

## 3. Objetivos Específicos por etapa

**TP1**
- Definir o problema de negócio e o ODS ao qual o projeto está alinhado.
- Estruturar o projeto segundo CRISP-DM e TDSP.
- Organizar os diretórios e artefatos iniciais do projeto.
- Construir uma aplicação demo em Streamlit com título, descrição, links de referência e uma tabela de amostra de dados.

**TP2**
- Aprimorar e evoluir a aplicação desenvolvida no TP1.
- Configurar o ambiente de desenvolvimento (repositório no GitHub, `requirements.txt` e ambiente virtual).
- Implementar uma interface mais interativa (filtros por estado e tipo, cadastro de organizações e importação/download de CSV).
- Integrar novas funcionalidades para melhorar a experiência do usuário e a performance da aplicação (dados do IBGE e notícias por estado).

**TP3**
- Transformar o app em uma aplicação com múltiplas páginas e menu de navegação.
- Salvar em CSV as organizações cadastradas e as notícias coletadas.
- Criar uma API com FastAPI, com rotas de consulta (GET) e cadastro (POST), e fazer o app ler e gravar todos os dados por ela.
- Coletar dados do IBGE (API) e notícias (Beautiful Soup).
- Preparar os dados para o uso de LLMs (resumo de notícias e perguntas e respostas).

**TP4**
- Escolher e justificar um modelo de linguagem para rodar localmente.
- Integrar o modelo ao FastAPI, com a rota `POST /processar_texto`.
- Padronizar as respostas da API com Response Models.
- Tratar erros da API com exceções HTTP claras (ex.: 503 quando o modelo não está disponível).

**TP5**
- Escolher o caminho da solução final com LLM: **sumarização de textos** (Opção 2), com modelo local.
- Resumir as notícias de cada estado com o modelo local, com prompts diferentes conforme a situação (resumo geral e resumo de urgência, para as notícias de fome, calamidades e emergências), e guardar os resultados.
- Criar o **Painel** interativo: caminho dos dados, gráficos, insight "onde agir primeiro?" (notícias urgentes × organizações cadastradas) e resumo com IA na mesma seção.
- Permitir coletar as notícias dos 11 estados de uma vez, pelo Painel.
- Atualizar os artefatos do TDSP (este Project Charter e o Data Summary Report).

## 4. Metas e Indicadores de Sucesso (KPIs)
Os principais indicadores do protótipo são: cruzar dados de excedentes e vulnerabilidade, atualizar as informações e realizar testes com organizações. O projeto está alinhado aos ODS 2, 12 e 17.

| Indicador | Situação no TP5 |
|---|---|
| Organizações na base | 17 (8 de Doação e 9 de Excedente), com cadastro e importação de novas |
| Pontos no mapa | 20 |
| Estados no escopo | 11 (SP, RJ, MG, DF, PR, RS, BA, PE, CE, AM, PA) |
| Estados com organização cadastrada | 9 de 11 (faltam AM e PA), além de 3 organizações de alcance nacional |
| Notícias coletadas | 96, das quais 86 com estado, nos 11 estados (AM 12, BA 8, CE 8, PR 8, RJ 8, SP 8, DF 7, PA 7, PE 7, RS 7, MG 6) e 10 sem estado (da fase TP1); o botão do Painel atualiza a coleta dos 11 estados de uma vez |
| Rotas da API | 12 |
| Modelo de linguagem local | Qwen2.5-0.5B-Instruct, usado em `POST /processar_texto` e na geração de resumos |
| Resumos gerados | Guardados em `Data/resumos_alimenta_mais.csv` e listados no Painel |
| Cruzamento excedente × vulnerabilidade | Pendente (IBGE-SIDRA/FAOSTAT). No lugar, o Painel cruza notícias urgentes × organizações por estado, como pista de onde agir primeiro |

## 5. Alinhamento com os ODS da Agenda 2030
- **ODS 2 – Fome Zero e Agricultura Sustentável (foco principal):** atua na meta 2.1 (acesso a alimentos seguros e nutritivos) ao conectar excedentes alimentares a populações em insegurança alimentar.
- **ODS 12 – Consumo e Produção Responsáveis:** atende à meta 12.3, que prevê reduzir pela metade o desperdício de alimentos per capita no varejo e no consumidor até 2030, ao dar visibilidade e agilizar o reaproveitamento de excedentes.
- **ODS 17 – Parcerias e Meios de Implementação:** o modelo depende da articulação entre setor privado, sociedade civil e poder público. A API facilita o compartilhamento de dados entre esses atores.

### 5.1 ESG: pilares ambiental e social
O projeto trabalha o **ESG** (ambiental, social e governança) com foco em dois pilares. A tabela diz, para cada um, o que o Painel entrega e para quem.

| Pilar | ODS | Indicador ou decisão do Painel | Para quem | Como melhora a decisão |
|---|---|---|---|---|
| **Ambiental (E):** reduzir o desperdício de alimentos | 12 (meta 12.3) | Gráfico Excedente × Doação por estado: centrais de excedente sem nenhuma organização de doação cadastrada no estado (no CSV versionado: DF, RS, BA, PE e CE) | Bancos de alimentos, ONGs e centrais de abastecimento | Mostra onde cadastrar organizações que recebam o excedente antes que ele vire lixo |
| **Social (S):** combater a fome e ampliar o acesso a alimentos | 2 (meta 2.1) | Insight "onde agir primeiro": estados com notícias urgentes (fome, calamidades, emergências) e nenhuma organização estadual cadastrada (hoje, o AM), com resumo das notícias urgentes feito pela IA | Gestores públicos de assistência social e ONGs | Ajuda a decidir onde agir primeiro e a ler rápido o que está sendo noticiado de urgente no estado |
| **Governança (G):** informação aberta e verificável | 17 | Resumos guardados com o modelo usado e a quantidade de notícias, e as manchetes exibidas ao lado do resumo para conferência | Gestores públicos e quem avalia o projeto | Dá rastreabilidade: dá para conferir de onde veio cada resumo |

**Limite importante:** o Painel não mede toneladas de alimento salvas nem pessoas atendidas. Seus indicadores são **pistas** de onde agir (excedente sem doação e notícias urgentes sem organização), e não resultados de impacto. Medir o impacto exigiria dados de doações realizadas, que ficam como evolução.

## 6. Público-Alvo
- **Primário:** bancos de alimentos e ONGs de combate à fome.
- **Secundário:** supermercados, feiras livres, CEASAs e produtores rurais.
- **Terciário:** gestores públicos municipais/estaduais de assistência social e segurança alimentar.

## 7. Stakeholders
- **Cientista de Dados:** coleta, tratamento e modelagem dos dados, integração com LLM.
- **Desenvolvedor de Aplicação:** desenvolvimento do dashboard em Streamlit e da API em FastAPI.
- **ONGs / Bancos de Alimentos:** usuários finais, validação dos requisitos e testes do protótipo.
- **Poder Público Municipal:** fornecimento de dados de apoio sobre vulnerabilidade social.

## 8. Metodologia: CRISP-DM x TDSP
O projeto utiliza CRISP-DM e TDSP de forma complementar. O CRISP-DM orienta as etapas de análise dos dados, enquanto o TDSP ajuda a organizar o desenvolvimento do projeto.

| TDSP | CRISP-DM |
|---|---|
| Business Understanding | Entendimento do Negócio |
| Data Acquisition and Understanding | Entendimento dos Dados |
| Modeling | Preparação e Modelagem |
| Deployment | Implantação |
| Customer Acceptance | Avaliação |

## 9. Arquitetura (TP3, TP4 e TP5)
- **Aplicação (Streamlit):** `app.py` (menu) e `pages/`, na ordem do menu: Início, Organizações (mapa, lista e cadastro), Notícias, Dados IBGE, Assistente com IA (API e LLM) e Painel. O Painel fica por último porque depende dos dados e das notícias já coletados.
- **API (FastAPI):** `api/main.py`, com documentação automática em `/docs`. É ela que lê e grava os CSVs.
- **Cliente da API:** `alimenta/cliente_api.py`. O app Streamlit não lê os CSVs diretamente: todas as páginas (organizações e mapa, notícias, IBGE, LLM e Painel) pedem os dados à API. Por isso a API precisa estar rodando para o app funcionar.
- **Modelo local:** `alimenta/llm_local.py` carrega e executa o modelo; `alimenta/llm_prep.py` monta os pedidos (prompts). `alimenta/` (dados, coleta, preparação para LLM) é usado pela API e pelo script de coleta.
- **Coleta em lote:** `scripts/coletar_dados.py` e, no TP5, o botão "Buscar notícias de todos os estados" do Painel.
- **Dados:** CSVs na pasta `Data/`.
- **Selenium:** não foi usado. O feed RSS do Google News é um XML estático e a API do IBGE devolve JSON: nenhuma das duas fontes depende de JavaScript, de cliques ou de formulários, então `requests` e Beautiful Soup resolvem.

## 10. Integração com LLM local (TP4 e TP5)
Foi integrado um modelo de linguagem que roda no próprio computador (HuggingFace Transformers), sem depender da nuvem.

- **Modelo:** `Qwen/Qwen2.5-0.5B-Instruct`, escolhido por ser leve, falar português e ter licença Apache 2.0.
- **Rota:** `POST /processar_texto`, com respostas padronizadas (Response Models) e erros tratados (422, 502, 503, 504 e 500).

| Aplicação | Dado de entrada |
|---|---|
| Resumo de notícias | Manchetes coletadas por estado |
| Perguntas e respostas | Organizações cadastradas (ex.: "Onde posso doar alimentos em MG?") |

A página API e LLM permite usar o modelo e baixar um corpus em JSON com as organizações e as notícias.

**TP5: sumarização como solução final.** A rota `POST /resumos/gerar` junta as manchetes de um estado, pede o resumo ao modelo e guarda o resultado. O caminho escolhido foi a sumarização (Opção 2) por ser o que mais aproveita os dados já coletados (notícias) e por caber em um computador comum.

**Como a solução resolve o problema (argumentação)**
- **Dados:** as organizações mostram a oferta (quem recebe ou distribui), as notícias mostram onde o tema está em evidência e o IBGE dá o tamanho do território.
- **IA:** ler dezenas de manchetes de cada estado não é prático para uma ONG ou um gestor. O modelo transforma muitas manchetes em um texto curto, usável em uma reunião.
- **Engenharia de prompts:** o pedido ao modelo muda conforme a situação. O resumo geral resume em até 3 frases o que o texto diz sobre desperdício e doação; o resumo de urgência pede os problemas urgentes ligados à alimentação (fome, calamidades, emergências) e onde acontecem. A API também aceita os estilos "gestor" e "tópicos". Todos os prompts mandam usar só o texto fornecido e não inventar informações, e a geração é determinística.
- **Insight:** o Painel marca as manchetes com sinal de urgência (enchente, estiagem, emergência, "passam fome", insegurança alimentar) e cruza com as organizações por estado. Estado com notícia urgente e nenhuma organização estadual tem prioridade alta: na base atual, o Amazonas. É uma pista de onde agir primeiro, e o resumo da IA é feito sobre essas notícias urgentes.

**Ciclo de Ciência de Dados no projeto**

| Fase | O que foi feito | Onde está |
|---|---|---|
| Entendimento do negócio | Problema, público, ODS e indicadores | Este documento |
| Obtenção e entendimento dos dados | API do IBGE, feed de notícias e curadoria das organizações | `alimenta/coleta.py`, `scripts/coletar_dados.py`, Data Summary Report |
| Preparação | Validação de tipo e UF, remoção de repetidos | `alimenta/dados.py` |
| Modelagem | Sumarização com LLM local, com prompts para o resumo geral e para o resumo de urgência | `alimenta/llm_local.py`, `alimenta/llm_prep.py` |
| Implantação | API FastAPI e app Streamlit com Painel | `api/main.py`, `pages/` |
| Avaliação | Painel (urgência × organizações), resumos guardados para conferência, medições do modelo | Página Painel, `Docs/LLM/medicoes.md` |

## 11. Riscos
- Disponibilidade e granularidade limitada de dados públicos sobre desperdício de alimentos e insegurança alimentar no Brasil.
- Restrições de acesso/legalidade em web scraping de determinados sites.
- Os cadastros ficam em arquivos CSV, que podem se perder em hospedagens com disco temporário.
- O app depende da API: se ela estiver fora do ar, o app mostra um aviso e não carrega os dados.
- As notícias vêm de um feed do Google News, que pode mudar de formato. O resumo usa só as manchetes, não o texto completo.
- O modelo de linguagem é pequeno: pode errar ou inventar detalhes, e é lento. Por isso o pedido manda usar só o texto fornecido, e o resultado deve ser conferido (o Painel mostra as manchetes usadas junto do resumo).
- Na primeira vez, o modelo precisa ser baixado (cerca de 1 GB).
- A contagem de notícias por estado depende do que foi coletado (na base atual há de 6 a 12 notícias por estado, e o botão do Painel atualiza a coleta). O insight é uma pista, não uma conclusão: a urgência é marcada por uma lista de palavras-chave, que pode errar, e organizações de alcance nacional não entram na contagem por estado.

## 12. Uso de IA
Partes do código e da documentação foram feitas com apoio do Claude e revisadas pela autora do projeto. O modelo de linguagem usado dentro da aplicação é o Qwen2.5-0.5B-Instruct.
