import os 

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

def impar_ou_par():
    num = int(input("Digite um numero: "))

    if num % 2 == 1:
        print("o numero é impar")

    else:
        print("o numero é par")


limpar_tela()
impar_ou_par()
