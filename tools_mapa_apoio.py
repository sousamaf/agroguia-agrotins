import requests
import os
import json
import jsonschema
from jsonschema import validate, ValidationError

def baixar_mapa(url: str = "https://central.to.gov.br/download/475331", destination: str = "mapa_agrotins_2026.pdf") -> str:
    """
    Realiza o download do mapa da Agrotins 2026 em formato PDF.
    
    Args:
        url: A URL de origem do arquivo PDF.
        destination: O caminho local onde o arquivo será salvo.
        
    Returns:
        Uma mensagem indicando o status do download.
    """
    try:
        print(f"Iniciando o download do mapa de: {url}")
        response = requests.get(url, stream=True, timeout=30)
        response.raise_for_status()
        
        with open(destination, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        
        if os.path.exists(destination):
            size = os.path.getsize(destination)
            return f"Sucesso: Mapa baixado e salvo em '{destination}' ({size} bytes)."
        else:
            return "Erro: O arquivo não foi encontrado após o download."
            
    except requests.exceptions.RequestException as e:
        return f"Erro de rede ao baixar o mapa: {str(e)}"
    except Exception as e:
        return f"Erro inesperado: {str(e)}"

def validar_json(json_path: str = "mapa_agrotins_2026.json", schema_path: str = "schema_ponto_interesse.json") -> str:
    """
    Valida o arquivo JSON de pontos de interesse contra o schema definido na Fase 2.
    
    Args:
        json_path: Caminho para o arquivo JSON a ser validado.
        schema_path: Caminho para o arquivo de schema JSON.
        
    Returns:
        Uma string indicando se a validação foi bem-sucedida ou detalhando o erro.
    """
    try:
        if not os.path.exists(json_path):
            return f"Erro: Arquivo JSON '{json_path}' não encontrado."
        if not os.path.exists(schema_path):
            return f"Erro: Arquivo de Schema '{schema_path}' não encontrado."
            
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        with open(schema_path, 'r', encoding='utf-8') as f:
            schema = json.load(f)
            
        validate(instance=data, schema=schema)
        return f"Sucesso: O arquivo '{json_path}' é válido de acordo com o schema '{schema_path}'."
        
    except ValidationError as e:
        # Formata o erro de forma amigável
        path = " -> ".join([str(p) for p in e.path])
        return f"Erro de Validação: {e.message} (Caminho: {path})"
    except json.JSONDecodeError as e:
        return f"Erro de Sintaxe JSON: {str(e)}"
    except Exception as e:
        return f"Erro inesperado na validação: {str(e)}"

if __name__ == "__main__":
    # Teste do método de download
    print("--- Testando Download ---")
    # resultado_download = baixar_mapa() # Comentado para evitar redownload em testes rápidos
    # print(resultado_download)
    
    # Teste do método de validação
    print("\n--- Testando Validação ---")
    resultado_validacao = validar_json()
    print(resultado_validacao)
