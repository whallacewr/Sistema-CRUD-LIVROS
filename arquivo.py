from pathlib import Path
import json

CAMINHO_ARQUIVO = Path(__file__).resolve().parent / "dados" / "acervo.json"

def carregar_livros():
    """Carrega os livros do arquivo JSON."""
    try:
        with open(CAMINHO_ARQUIVO, "r", encoding="utf-8") as arquivo:
         livros = json.load(arquivo)

        return livros


    except FileNotFoundError:
       print("Arquivo não encontrado. Iniciando acervo vazio.")
       return []


def salvar_livros(livros):
 """Salva os livros no arquivo JSON."""
 with open(CAMINHO_ARQUIVO, "w", encoding="utf-8") as arquivo:
   json.dump(livros, arquivo, ensure_ascii=False, indent=4)
  