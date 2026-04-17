import random

PALAVRAS = [
    "python",
    "programacao",
    "teclado",
    "internet",
    "computador"
]

def pegar_palavra():
    return random.choice(PALAVRAS)