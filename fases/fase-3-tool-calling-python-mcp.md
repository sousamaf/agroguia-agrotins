# Fase 3: Tool calling, Python e MCP

## Propósito de desenvolvimento

Mostrar que a IA pode deixar de responder apenas por memoria ou texto de contexto e passar a usar ferramentas locais para consultar dados estruturados.

Esta fase tem dois movimentos: primeiro, scripts Python simples; depois, exposição dessas capacidades por meio de um servidor MCP próprio.

## Objetivo

Criar funções em Python para consultar `mapa_agrotins_2026.json` e, em seguida, encapsular essas funções em um servidor MCP local.

## Ferramentas Python esperadas

`tools_mapa.py` deve oferecer funções como:

- `buscar_por_nome(nome)`;
- `listar_por_tipo(tipo)`;
- `listar_referencias_proximas(id_ponto)`;
- tratamento de erro quando o ponto solicitado não existir;
- saída em formato previsível, compatível com o contrato definido.

## Servidor MCP esperado

`mcp_agrotins` deve expor pelo menos:

- uma ferramenta de busca por nome;
- uma ferramenta de listagem por tipo;
- uma resposta padronizada para sucesso;
- uma resposta padronizada para erro;
- documentação mínima de como conectar o servidor ao ambiente usado em aula.

## Passos esperados do workflow

1. Ler `mapa_agrotins_2026.json`.
2. Criar funções Python de consulta.
3. Testar as funções localmente.
4. Padronizar saídas de sucesso e erro.
5. Demonstrar perguntas simples usando as funções.
6. Expor as funções por um servidor MCP local.
7. Conectar o MCP ao ambiente usado na demonstração.

## Exemplos de perguntas para demonstração

- Onde há banheiro?
- Quais pontos são de alimentação?
- O que fica próximo ao posto de saúde?
- Existe algum expositor com nome parecido com tecnologia?

## Entrega clara

- `tools_mapa.py`
- `mcp_agrotins`
- exemplos de chamadas e respostas

## Demonstração mínima

Ao final da videoaula, deve ser possível executar uma consulta por script e uma consulta via MCP, mostrando que a IA passa a usar ferramenta em vez de responder apenas pelo texto do prompt.

## Validação simplificada

O estudante poderá implementar ou adaptar uma função de busca sobre um JSON fornecido.

## Fora do escopo

- Rota real com georreferenciamento.
- Banco de dados externo obrigatório.
- Deploy em nuvem.
- Autonomia multiagente.
- Interface grafica completa.

## Critérios de conclusão

- As funções consultam o JSON corretamente.
- Erros previsíveis são tratados.
- As respostas seguem formato consistente.
- O MCP expõe ferramentas pequenas e compreensíveis.

