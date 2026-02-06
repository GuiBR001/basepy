import os

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def idademais18():
    idadesmaisnome = {}

    for n in range(0, 3):
        nome = str(input("digite seu nome: "))
        idade = int(input("digite sua idade: "))

        idadesmaisnome[nome] = idade

    for nome, idade in idadesmaisnome.items():
        if idade >= 18:
            print(f"{nome} é maior de idade!")
        else:
            print(f"{nome} não é maior de idade!")



limpar_tela()
idademais18()

