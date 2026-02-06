import os 

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def dirige(idade: int) -> bool:
    
    if idade >= 18:
        return True
    else:
        return False
    
limpar_tela()
idade = int(input("Digite sua idade: "))

pode = dirige(idade)

if pode == True:
    print("")
    print("Sim, Você pode dirigir!")

else:
    print("")
    print("Não, você não pode dirigir!")