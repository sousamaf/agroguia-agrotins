# MCP AgroGuia Agrotins

Servidor MCP local para expor ferramentas de consulta ao mapa estruturado da Agrotins 2026.

## Ferramentas

- `buscar_ponto_por_nome`
- `listar_pontos_por_tipo`
- `obter_ponto_por_id`

## Execução

```bash
python -m mcp_agroguia.server
```

## Entradas

O servidor usa o arquivo:

- `mapa_agrotins_2026.json`

## Contrato de resposta

Toda ferramenta retorna:

```json
{
  "ok": true,
  "resultado": [],
  "erro": null
}
```

- `ok`: Indica se a operação foi bem-sucedida.
- `resultado`: Contém os dados retornados pela ferramenta.
- `erro`: Contém mensagens de erro, se houver.