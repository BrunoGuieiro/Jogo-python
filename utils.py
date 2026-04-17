def mostrar(palavra, letras):
    resultado = ""
    for letra in palavra:
        if letra in letras:
            resultado += letra + " "
        else:
            resultado += "_ "
    return resultado