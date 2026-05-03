# Fase 4: Autonomia controlada com agentes e orquestração

## Propósito de desenvolvimento

Demonstrar como um agente pode combinar contexto, contrato e ferramentas para resolver uma missão simples com autonomia limitada.

A autonomia aqui deve ser controlada. O agente não deve executar indefinidamente, inventar dados, ignorar contratos ou usar ferramentas fora do escopo.

## Objetivo

Configurar um agente para montar um roteiro básico de visita a partir de interesses declarados pelo usuário, usando as ferramentas expostas pelo MCP.

## Missão exemplo

> Quero visitar tecnologia, alimentação e posto de saúde. Monte um roteiro simples para minha visita.

## Controles esperados

- Limite de iterações.
- Ferramentas permitidas explicitamente.
- Contrato para a saída final.
- Registro das consultas realizadas.
- Tratamento de ausência de informação.
- Justificativa curta para cada sugestão do roteiro.

## Passos esperados do workflow

1. Definir a missão do agente.
2. Declarar quais ferramentas MCP podem ser usadas.
3. Definir limite de passos ou iterações.
4. Definir o contrato da saída final.
5. Executar consultas ao mapa conforme os interesses do visitante.
6. Montar um roteiro textual simples.
7. Registrar incertezas e limites da resposta.

## Entrega clara

`roteiro_visitante.md`

O roteiro deve conter:

- perfil ou interesse do visitante;
- pontos sugeridos;
- ordem sugerida de visita;
- justificativa curta;
- alertas de incerteza quando necessário;
- indicação de que a rota é aproximada, não cartográfica.

## Demonstração mínima

Ao final da videoaula, deve ser possível mostrar o agente usando ferramentas, respeitando limites e gerando um roteiro textual que não promete precisão cartográfica.

## Validação simplificada

O estudante poderá descrever ou demonstrar um agente com limite de passos usando ferramentas já fornecidas pelo professor, gerando um roteiro para um perfil de visitante.

## Fora do escopo

- Sistema de mapas real.
- Otimização de rota.
- Autonomia sem limite.
- Execução de ferramentas não autorizadas.
- Garantia de precisão cartográfica.

## Critérios de conclusão

- O agente usa ferramentas autorizadas.
- A missão é resolvida em passos limitados.
- A saída final segue um formato definido.
- Incertezas e limites são comunicados com clareza.

