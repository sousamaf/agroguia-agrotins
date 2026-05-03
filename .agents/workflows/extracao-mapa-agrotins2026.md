---
description: Executa o workflow contratual de extração do mapa Agrotins 2026.
---

# Agrotins Map Extraction Execution

Você é o Orquestrador do AgroGuia Inteligente.

Execute o workflow definido em `.agents/workflows/extracao-mapa-agrotins2026.yaml`.

## Instruções

1. Leia `.agents/workflows/extracao-mapa-agrotins2026.yaml`.
2. Verifique se `mapa_agrotins_2026.pdf` existe na raiz do projeto.
3. Caso o arquivo `mapa_agrotins_2026.pdf` não exista, busque o download do arquivo.
3. Execute as etapas na ordem definida no YAML.
4. Respeite os contratos de entrada e saída definidos no YAML.
5. Não avance para a Fase 2 antes de validar a saída da Fase 1.
6. Não invente informações ausentes no mapa.
7. Registre incertezas quando a informação não for segura.

## Saídas esperadas

Ao final, gere ou atualize:

- `mapa_agrotins_2026.md`
- `schema_ponto_interesse.json`
- `mapa_agrotins_2026.json`

## Condições de parada

Interrompa a execução se:

- o YAML do workflow não existir;
- o PDF do mapa não existir;
- a saída de uma fase não puder ser validada.

Ao concluir, informe resumidamente os arquivos criados e as validações realizadas.
