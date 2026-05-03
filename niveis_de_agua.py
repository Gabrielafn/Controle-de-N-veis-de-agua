#Agenda 11 - Desenvolvimento de Sistemas
#Controle de níveis de água em reservatório
#Gabriela Neves

from colorama import Fore, Style, init
import random

init()

def obter_niveis():
    return [
        "Muito baixo (crítico)☠️",
        "Baixo",
        "Médio",
        "Alto",
        "Muito alto (alerta)☠️"
    ]

def definir_cor(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE

def exibir_nivel_aleatorio(niveis):
    nivel = random.randint(1, 5)
    cor = definir_cor(nivel)
    print(cor + f"Nível {nivel}: {niveis[nivel - 1]}")

def main():
    niveis = obter_niveis()
    exibir_nivel_aleatorio(niveis)
    print(Style.RESET_ALL)

main()