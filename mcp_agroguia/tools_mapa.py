import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MAPA_JSON = BASE_DIR.parent / "mapa_agrotins_2026.json"


def carregar_pontos():
    with MAPA_JSON.open("r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    return dados["pontos_de_interesse"]


def resposta_ok(resultado):
    return {
        "ok": True,
        "resultado": resultado,
        "erro": None,
    }


def resposta_erro(codigo, mensagem):
    return {
        "ok": False,
        "resultado": [],
        "erro": {
            "codigo": codigo,
            "mensagem": mensagem,
        },
    }


def buscar_por_nome(nome):
    pontos = carregar_pontos()
    termo = nome.lower()

    encontrados = [
        ponto for ponto in pontos
        if termo in ponto["nome"].lower()
    ]

    if not encontrados:
        return resposta_erro(
            "ponto_nao_encontrado",
            f"Nenhum ponto encontrado para o nome: {nome}"
        )

    return resposta_ok(encontrados)


def listar_por_tipo(tipo):
    pontos = carregar_pontos()
    termo = tipo.lower()

    encontrados = [
        ponto for ponto in pontos
        if ponto["tipo"].lower() == termo
    ]

    if not encontrados:
        return resposta_erro(
            "tipo_nao_encontrado",
            f"Nenhum ponto encontrado para o tipo: {tipo}"
        )

    return resposta_ok(encontrados)


def obter_por_id(id_ponto):
    pontos = carregar_pontos()

    for ponto in pontos:
        if ponto["id"] == id_ponto:
            return resposta_ok([ponto])

    return resposta_erro(
        "ponto_nao_encontrado",
        f"Nenhum ponto encontrado para o id: {id_ponto}"
    )
