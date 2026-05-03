from mcp.server.fastmcp import FastMCP

from tools_mapa import buscar_por_nome, listar_por_tipo, obter_por_id

mcp = FastMCP("AgroGuia Agrotins")


@mcp.tool()
def buscar_ponto_por_nome(nome: str) -> dict:
    """Busca pontos de interesse pelo nome."""
    return buscar_por_nome(nome)


@mcp.tool()
def listar_pontos_por_tipo(tipo: str) -> dict:
    """Lista pontos de interesse por tipo."""
    return listar_por_tipo(tipo)


@mcp.tool()
def obter_ponto_por_id(id_ponto: str) -> dict:
    """Obtém um ponto de interesse pelo ID."""
    return obter_por_id(id_ponto)


if __name__ == "__main__":
    mcp.run()
