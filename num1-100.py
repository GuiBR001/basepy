import os 

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

def umacem():
    lista_num = []

    for n in range(0, 100):
        lista_num.append(n)
    print(lista_num)
    soma = sum(lista_num)
    print(soma)

limpar_tela()
umacem()