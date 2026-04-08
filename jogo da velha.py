import os
os.system('cls')

tabuleiro = [
    ["-", "-", "-"],
    ["-", "-", "-"],
    ["-", "-", "-"]
]

# mostrar tabulaeiro

jogador = "X"


def mostrar_tabuleiro():
    for i in range(0, 3):
        for j in range(0, 3):
            print(f'{tabuleiro[i][j]:^3} |', end='')
        print()


def jogada():
    global jogador
    try:
        pos = int(input(f"VEZ DE: [ {jogador} ]: "))
        if pos > 9 or pos < 1:
            print("Digite apenas numeros entre 1 e 9: ")

        match pos:
            case 1:
                tabuleiro[2][0] = jogador
            case 2:
                tabuleiro[2][1] = jogador
            case 3:
                tabuleiro[2][2] = jogador
            case 4:
                tabuleiro[1][0] = jogador
            case 5:
                tabuleiro[1][1] = jogador
            case 6:
                tabuleiro[1][2] = jogador
            case 7:
                tabuleiro[0][0] = jogador
            case 8:
                tabuleiro[0][1] = jogador
            case 9:
                tabuleiro[0][2] = jogador

    except:
        print("APENAS NUMEROS")

    if jogador == "X":
        jogador = "O"
    else:
        jogador = "X"


# codigo principal
for c in range(0, 9):

    mostrar_tabuleiro()
    jogada()

    os.system('cls')
