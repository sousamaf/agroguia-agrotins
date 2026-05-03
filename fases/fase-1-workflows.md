# Fase 1: Workflows

## Propósito de desenvolvimento

Mostrar que uma IA precisa trabalhar em etapas para lidar com um documento real. A fase transforma uma tarefa aberta, "entender o mapa", em um workflow simples e repetível.

## Objetivo

Construir um workflow que leia o mapa da Agrotins 2026, identifique pontos de interesse e produza uma descrição textual organizada para servir de base ao AgroGuia Inteligente.

## Passos esperados do workflow

1. Obter ou disponibilizar o PDF do mapa no projeto. Mapa oficial da Agrotins 2026, disponível em <https://central.to.gov.br/download/475331>
2. Ler o mapa com apoio humano e/ou assistido por IA.
3. Identificar pontos de interesse relevantes.
4. Classificar cada ponto por tipo.
5. Registrar localização aproximada e referência visual.
6. Marcar incertezas quando o mapa não permitir afirmação segura.
7. Gerar uma descrição textual organizada.

## Entrega clara

`mapa_agrotins_2026.md`

O arquivo deve conter pelo menos:

- descrição geral do mapa;
- tabela com pelo menos 8 pontos de interesse;
- campos como nome, tipo, localização aproximada e observação;
- incertezas registradas de forma explicita.

## Demonstração mínima

Ao final da videoaula, deve ser possível abrir `mapa_agrotins_2026.md` e mostrar que o PDF visual foi convertido em uma descrição textual organizada, ainda sem contrato formal.

## Validação simplificada

O estudante escolhe 5 pontos do mapa e gera uma tabela com nome, tipo, localização aproximada e observação.

A verificação deve medir clareza do workflow e qualidade da organização, não completude do mapa.

## Fora do escopo

- JSON Schema.
- Validação automática.
- Ferramentas Python.
- Servidor MCP.
- Roteamento real.
- Agente autônomo.

## Criterios de conclusão

- O workflow tem etapas claras.
- A saida textual é compreensível.
- As incertezas foram registradas.
- A entrega prepara naturalmente a criação do contrato na Fase 2.

## Fluxo do workflow

```mermaid
flowchart LR
    A["Início da Fase 1"] --> B["Obter o mapa oficial da Agrotins 2026"]
    B --> C["Salvar ou referenciar o PDF no projeto"]
    C --> D["Ler o mapa com apoio humano e/ou IA"]

    D --> E["Identificar pontos de interesse"]
    E --> F{"Há pelo menos 8 pontos relevantes?"}

    F -- "Não" --> E
    F -- "Sim" --> G["Classificar cada ponto por tipo"]

    G --> H["Registrar localização aproximada"]
    H --> I["Registrar referência visual ou observação"]

    I --> J{"A informação é segura?"}
    J -- "Sim" --> K["Marcar como informação confiável"]
    J -- "Não" --> L["Registrar incerteza explicitamente"]

    K --> M["Organizar os dados em tabela"]
    L --> M

    M --> N["Escrever descrição geral do mapa"]
    N --> O["Gerar mapa_agrotins_2026.md"]

    O --> P{"Markdown está claro e completo?"}
    P -- "Não" --> Q["Revisar descrição, tabela e incertezas"]
    Q --> O

    P -- "Sim" --> R["Entrega da Fase 1 concluída"]
```
