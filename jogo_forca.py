from palavras import pegar_palavra
from utils import mostrar

def jogar():
    palavra = pegar_palavra()
    letras = []
    tentativas = 6

    print("Jogo da Forca")

    while tentativas > 0:
        print("\nPalavra:", mostrar(palavra, letras))

        letra = input("Digite uma letra: ").lower()

        if letra in letras:
            print("Já tentou!")
            continue

        if letra in palavra:
            print("Acertou!")
            letras.append(letra)
        else:
            print("Errou!")
            tentativas -= 1

        ganhou = True
        for l in palavra:
            if l not in letras:
                ganhou = False

        if ganhou:
            print("Você ganhou! Palavra:", palavra)
            return

    print("Você perdeu! Palavra:", palavra)