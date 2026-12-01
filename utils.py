GENEROS = (
   "Romance",
   "Ficção",
   "Cordel",
   "Poesia",
   "Didático",
   "Infantil",
   "Biografia",
   "Outros"
)

ESTADOS_CONSERVACAO = (
   "Ótimo",
   "Bom",
   "Regular"
)


def validar_inteiro(valor):
    """Verifica se o valor é inteiro."""
    try:
        int(valor)
        return True
    except ValueError:
        return False

def validar_decimal(valor):
    """Verifica se o valor é decimal"""
    try:
        float(valor)
        return True
    except ValueError:
        return False

def validar_texto(valor):
    """Verifica se o texto não está vazio"""
    return bool(valor.strip()) 

def validar_isbn(isbn):
    """Verifica se o ISBN possui 13 dígitos"""
    isbn = isbn.strip()

    return isbn.isdigit() and len(isbn) == 13

def validar_preco(valor):
    """Verifica se o preço é maior que zero"""
    try:
     preco = float(valor)

     if preco > 0:
        return True
     else:
        return False
    
    except ValueError:
     return False

def validar_quantidade(valor):
   """Verifica se a quantidade é um inteiro não negativo"""
   if validar_inteiro(valor):
      return int(valor) >= 0

   return False

def validar_genero(genero):
   """Verifica se o gênero está entre as opções permitidas"""
   return genero in GENEROS

def validar_estado(estado):
   """Verifica se o estado de conservação é permitido"""
   return estado in ESTADOS_CONSERVACAO