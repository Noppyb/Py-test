def somar(a, b):
    """
    Essa funcao soma dois valores e devolve o resultado.
    """
    return a + b

def mostrar_mensagem(nome, idade):
    """
    Essa funcao mostra uma mensagem personalizada usando nome e idade.
    """
    print(f"Ola {nome}, voce tem {idade} anos!")

resultado = somar(5, 3)
print("Resultado da soma:", resultado)

mostrar_mensagem("Ana", 17)
mostrar_mensagem("João", 20)

