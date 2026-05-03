# Fase 2: Workflows + contratos

## Propósito de desenvolvimento

Mostrar que a IA pode produzir dados em formato previsível quando existe um contrato explícito. A fase transforma a descrição textual da Fase 1 em uma estrutura JSON validável.

## Objetivo

Criar um contrato JSON para representar pontos de interesse do mapa e converter o conteúdo de `mapa_agrotins_2026.md` para `mapa_agrotins_2026.json`, respeitando o schema.

## Contrato esperado

O schema deve representar um ponto de interesse com campos como:

- `id`;
- `nome`;
- `tipo`;
- `localizacao_aproximada`;
- `referencia_visual`;
- `confianca`;
- `observacoes`.

## Passos esperados do workflow

1. Revisar a tabela criada na Fase 1.
2. Definir os campos obrigatórios do ponto de interesse.
3. Criar `schema_ponto_interesse.json`.
4. Converter a descrição textual em `mapa_agrotins_2026.json`.
5. Validar o JSON contra o schema.
6. Corrigir pelo menos um erro de estrutura gerado pela IA.
7. Registrar o formato de saída esperado.

## Entrega clara

- `schema_ponto_interesse.json`
- `mapa_agrotins_2026.json`

Esses arquivos devem permitir demonstrar:

- campos obrigatórios;
- tipos esperados;
- valores controlados quando fizer sentido;
- validação de estrutura;
- correção de pelo menos um erro gerado pela IA.

## Demonstração mínima

Ao final da videoaula, deve ser possível mostrar uma validação funcionando e explicar por que o contrato reduz ambiguidade na saída da IA.

## Validação simplificada

O estudante deve validar pelo menos 3 pontos de interesse em texto e no JSON válido conforme um schema fornecido.

## Fora do escopo

- Cálculo de distância.
- Consulta por ferramenta externa.
- MCP.
- Agente autônomo.
- Interface gráfica.

## Critérios de conclusão

- O schema representa o ponto de interesse de forma simples.
- O JSON segue o contrato.
- A validação detecta erro estrutural.
- A entrega prepara naturalmente a criação das ferramentas na Fase 3.

