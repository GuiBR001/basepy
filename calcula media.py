import os

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def calcula_media():
    lista_media = []

    n1  = int(input("digite um numero: "))
    n2  = int(input("digite mais um numero: "))
    n3  = int(input("digite mais um numero: "))
    n4  = int(input("digite mais um numero: "))

    lista_media.append(n1)
    lista_media.append(n2)
    lista_media.append(n3)
    lista_media.append(n4)

    media = sum(lista_media) / len(lista_media)
    print(f"A media é {media}")


limpar_tela()
calcula_media()


