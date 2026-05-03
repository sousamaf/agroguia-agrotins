---
description: Extração de Dados do Mapa Agrotins 2026. Este documento define o procedimento padrão para transformar o mapa visual da Agrotins 2026 em uma descrição textual organizada e estruturada.
---

# Workflow: Extração de Dados do Mapa Agrotins 2026

## Passo 1: Aquisição do Mapa

Verificar a disponibilidade do arquivo localmente, caso não tenha, busque no endereço https://central.to.gov.br/download/475331. Caso não esteja disponível, solicitar o arquivo ao professor.

## Passo 2: Leitura e Análise

Utilizar ferramentas de extração de texto (IA ou scripts) para identificar rótulos e legendas no PDF. Cruzar informações visuais com o texto extraído para garantir precisão.

### Passo 3: Identificação de Pontos de Interesse (POI)
- Selecionar pelo menos 8 pontos relevantes.
- Critérios de seleção: Diversidade (Expositores, Praça de Alimentação, Banheiros, Áreas de Demonstração, Entradas).

### Passo 4: Classificação e Localização
Para cada ponto, determinar:
- **Nome:** Identificação clara no mapa.
- **Tipo:** Categoria (Ex: Expositor, Serviço, Alimentação).
- **Localização:** Referência aproximada (Ex: "Lado Norte", "Próximo à Entrada Principal", "Bloco A").
- **Observação:** Detalhes adicionais visíveis.

### Passo 5: Registro de Incertezas
- Identificar qualquer informação que não esteja clara ou que dependa de interpretação subjetiva.
- Registrar essas dúvidas explicitamente para validação futura.

## Passo 6: Segurança da Informação

Registrar se "A informação é segura?" e "A informação é confiável?" para cada ponto identificado:
- Registrar incerteza explicitamente ou 
- Marcar como informação confiável

## Passo 7: Formato de Saída (`mapa_agrotins_2026.md`)

O arquivo final deve seguir este template:

```markdown
# Descrição do Mapa Agrotins 2026

## Visão Geral
[Descrever brevemente a estrutura do evento baseada no mapa]

## Tabela de Pontos de Interesse (POI)
| Nome | Tipo | Localização Aproximada | Observação | Segurança da Informação |
| :--- | :--- | :--- | :--- | :--- |
| Exemplo | Serviço | Perto da Entrada | ... | ... |

## Registro de Incertezas
- [Item 1]: Descrição do porquê a informação não é 100% segura.
```
