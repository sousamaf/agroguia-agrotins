# AgroGuia Inteligente da Agrotins 2026

Repositório didático para demonstrar, em fases, como uma IA generativa pode evoluir de uma assistente baseada em contexto para um pequeno sistema com workflows, contratos, ferramentas, MCP e autonomia controlada.

O projeto usa como fio condutor o mapa oficial da Agrotins 2026, disponivel em <https://central.to.gov.br/download/475331>. A proposta não é construir um sistema cartográfico completo, mas mostrar o processo de engenharia: transformar um documento visual e pouco estruturado em dados, validações, ferramentas e uma orquestração simples.

## Problema central

O mapa da Agrotins 2026 é um documento oficial, visual e estático. Ele contém espaços, expositores, áreas, serviços e referências posicionais, mas não entrega esses dados como API, planilha limpa ou banco de dados.

A pergunta que guia a trilha é:

> Como transformar um mapa em PDF, pouco estruturado, em uma base operacional para um assistente de IA capaz de orientar visitantes da Agrotins?

## Propósito didático

Este repositório será usado para demonstrar a construção incremental de um sistema com IA. Cada fase introduz um novo instrumento técnico, sempre sobre o mesmo problema e os mesmos artefatos, para que a turma perceba a evolução do projeto sem trocar de contexto.

A trilha parte da suposição de que o estudante já conhece e usa PRD e Skills. A partir disso, o projeto adiciona progressivamente:

- workflows;
- workflows com contratos;
- validação por JSON Schema;
- controle de formato de saída;
- scripts Python como ferramentas;
- tool calling;
- servidor MCP próprio;
- agentes com autonomia limitada;
- orquestração controlada.

O foco pedagógico não é fazer a IA "adivinhar" tudo sozinha. O foco é mostrar como TADS organiza processos, dados, contratos, código, ferramentas e limites de execução para transformar uma IA em parte de um sistema.

## Visão geral das fases

| Fase | Instrumento principal | Desenvolvimento demonstrado | Guia |
|---|---|---|---|
| Fase 0 | Skills | Uso de capacidades já conhecidas para apoiar leitura, organização e escrita. | Fase 0 |
| Fase 1 | Workflows | Decomposição de uma tarefa aberta em etapas repetíveis. | [Fase 1](fases/fase-1-workflows.md) |
| Fase 2 | Workflows + contratos | Conversão da descrição textual em dado estruturado validável. | [Fase 2](fases/fase-2-workflows-contratos.md) |
| Fase 3 | Tool calling + Python + MCP | Consulta operacional aos dados por scripts e exposição por MCP. | [Fase 3](fases/fase-3-tool-calling-python-mcp.md) |
| Fase 4 | Agentes e orquestração | Autonomia controlada para montar roteiros com ferramentas e limites. | [Fase 4](fases/fase-4-agentes-orquestracao.md) |

## Artefatos previstos

| Artefato | Fase | Finalidade |
|---|---|---|
| `README.md` | 0 | Visão geral do projeto. |
| `mapa_agrotins_2026.pdf` | 1 | Documento oficial usado como fonte inicial. |
| `mapa_agrotins_2026.md` | 1 | Descrição textual simplificada do mapa. |
| `schema_ponto_interesse.json` | 2 | Contrato de validação dos pontos de interesse. |
| `mapa_agrotins_2026.json` | 2 | Estrutura de dados com pontos extraidos do mapa. |
| `tools_mapa.py` | 3 | Funções locais de busca e consulta sobre o JSON. |
| `mcp_agrotins` | 3 | Servidor MCP local que expoe as ferramentas do mapa. |
| `roteiro_visitante.md` | 4 | Saída final produzida pelo agente para um perfil de visitante. |

## Correspondencia com videoaulas

| Videoaula | Fase principal | Pergunta orientadora | Resultado visivel |
|---|---|---|---|
| Aula 12 | Fase 1 | Como transformar um PDF visual em uma descrição organizada para a IA usar? | Markdown com pontos de interesse. |
| Aula 13 | Fase 2 | Como garantir que a IA entregue dados em um formato previsível? | JSON validado por contrato. |
| Aula 14 | Fase 3 | Como fazer a IA consultar dados reais em vez de responder de memória? | Scripts de busca sobre o JSON. |
| Aula 15 | Fase 3 e Fase 4 | Como transformar ferramentas soltas em um assistente que planeja um roteiro? | MCP, agente e roteiro textual. |

## Principios de escopo

- O projeto deve permanecer simples e demonstrável.
- Dados incertos devem ser marcados como incertos.
- A IA deve seguir contratos e formatos definidos.
- Ferramentas devem ter entradas e saidas previsíveis.
- O MCP deve expor capacidades pequenas e compreensíveis.
- Agentes devem operar com limites claros.
- A trilha deve evidenciar o processo de engenharia, não apenas o resultado final.

