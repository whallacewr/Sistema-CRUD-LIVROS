from pathlib import Path
import json

CAMINHO_ARQUIVO = Path(__file__).resolve().parent / "dados" / "acervo.json"

def carregar_livros():
    try:
     with open(CAMINHO_ARQUIVO, "r", encoding="utf-8")as arquivo:
      livros = json.load(arquivo)

     return livros


    except FileNotFoundError:
      print("Arquivo não encontrado. Iniciando acervo vazio.")
      return []


def salvar_livros(livros):
 with open(CAMINHO_ARQUIVO, "w", encoding="utf-8") as arquivo:
   json.dump(livros, arquivo, ensure_ascii=False, indent=4)
  