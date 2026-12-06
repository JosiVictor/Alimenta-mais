# Data Summary Report — Alimenta+

## 1. Fontes de dados
| Fonte | Dado | Método | Uso | Status |
|---|---|---|---|---|
| FAOSTAT | Dados agrícolas e desperdício | API | Analisar perdas de alimentos | Planejado |
| IBGE – SIDRA | Dados sociais e demográficos | API | Identificar regiões vulneráveis | Planejado |
| ONGs e bancos de alimentos | Locais e informações sociais | Curadoria manual, com cadastro e importação de CSV no app | Encontrar pontos de coleta e distribuição | Em uso |
| IBGE – API de Localidades | Municípios e mesorregiões por estado | API | Página Dados IBGE | Em uso |
| Google News (RSS) | Manchetes sobre desperdício e doação e sobre urgência alimentar (fome, calamidades, emergências) | Web scraping (Beautiful Soup), com duas buscas por estado | Páginas Notícias e Painel, e resumo com LLM | Em uso |

## 2. Dados utilizados por etapa
- **TP1:** amostra de dados simulados, para demonstrar a aplicação.
- **TP2:** organizações de doação e excedente, municípios por estado (IBGE) e notícias por estado.
- **TP3:** os mesmos dados, agora salvos em `Data/` e usados também pela API:
  - `organizacoes_alimenta_mais.csv`: 17 organizações (tipo Doação ou Excedente)
  - `pontos_alimenta_mais.csv`: 20 pontos com coordenadas, para o mapa
  - `noticias.csv`: notícias coletadas por estado
  - `municipios_por_uf.csv`: municípios por estado. Esse arquivo não vem no repositório: é criado ao rodar `python -m scripts.coletar_dados`.
- **TP5:** os dados passam a alimentar o **Painel**, que marca as notícias urgentes, cruza com as organizações por estado (insight "onde agir primeiro?") e mostra o resumo gerado pela IA. A urgência é marcada por uma lista de palavras-chave aplicada às manchetes (enchente, estiagem, emergência, "passam fome", insegurança alimentar, entre outras), sem alterar o CSV.
  - `resumos_alimenta_mais.csv`: resumos das notícias de cada estado (estado, estilo, texto, modelo, quantidade de notícias, data e tempo). É criado ao gerar o primeiro resumo.
  - Retrato da base em 05/12/2026: 17 organizações (8 de Doação e 9 de Excedente; 14 em 9 estados e 3 nacionais; sem organização estadual em AM e PA), 20 pontos em 11 estados e 96 notícias (86 com estado, nos 11 estados: AM 12; BA, CE, PR, RJ e SP 8 cada; DF, PA, PE e RS 7 cada; MG 6; e 10 sem estado, da fase TP1), sem links repetidos e com 77 fontes diferentes. AM e PA têm notícias, mas nenhuma organização estadual cadastrada. Esses números mudam a cada coleta ou cadastro.

## 3. Evolução da coleta (TP2 → TP5)
| Assunto | TP2 | TP3 em diante |
|---|---|---|
| IBGE | Quantidade de municípios do estado | Lista de municípios com mesorregião e microrregião, e ranking por mesorregião |
| Notícias | Manchetes do estado mostradas no app | Notícias salvas em CSV, com estado, fonte, data e link, sem repetição |
| Organizações | Cadastro e importação de CSV no app | Mesmo cadastro, agora gravado pela API e validado (tipo, UF e repetidas) |
| Coleta em lote | Não havia | Script que coleta os 11 estados de uma vez; no TP5, também um botão no Painel ("Buscar notícias de todos os estados") |
| Acesso aos dados | O app lia os dados direto | O app lê e grava tudo pela API |

## 4. Cuidados
- Utilizar fontes públicas e confiáveis.
- Evitar dados pessoais.
- Verificar a atualização dos dados.
- Respeitar as regras dos sites durante o web scraping.
- Organizações e notícias repetidas não são salvas duas vezes.
- As coordenadas do mapa são aproximadas (capital de cada estado), e a veracidade das notícias não é verificada.
- O projeto cobre 11 estados, apenas parte do país.
- A cobertura de notícias é desigual: a quantidade de notícias por estado depende do que a coleta trouxe (na base atual, de 6 a 12 por estado, nos 11 estados). O insight do Painel depende disso; para comparar estados, use o botão de coleta em todos os estados. As notícias coletadas antes da busca de urgência foram obtidas só pela busca geral: para ter mais notícias urgentes, rode a coleta de novo.
- A marcação de urgência é uma regra simples de palavras-chave e pode errar (marcar uma notícia que não é urgente ou deixar passar uma que é).
- O resumo usa só as manchetes, não o texto completo das notícias.

## 5. Uso com LLM (TP4 e TP5)
As manchetes e as descrições das organizações são enviadas, como texto, ao modelo local para o resumo de notícias e para perguntas e respostas sobre onde doar. Nada é enviado para a nuvem. As perguntas e respostas livres não são salvas. A página API e LLM (Assistente com IA no menu) também gera o corpus em JSONL com esses dados. O modelo escolhido está em `Docs/LLM/escolha_do_modelo.md`.

**No TP5**, o modelo resume até 12 manchetes recentes do estado escolhido, com um prompt de resumo geral ou, quando há notícias urgentes, com um prompt de urgência (a API também aceita os estilos "gestor" e "tópicos"). Quando há notícias urgentes no estado, só elas são resumidas. O resumo é guardado em `resumos_alimenta_mais.csv` junto do modelo usado e da quantidade de notícias, e o Painel mostra as manchetes usadas ao lado do resumo, para conferência.
