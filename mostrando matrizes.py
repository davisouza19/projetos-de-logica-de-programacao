import os
os.system('cls')
matriz = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]

]
for i in range(0, 4):
    for j in range(0, 4):
        matriz[i][j] = int(input(f"digite o valor na posiçao: [{i} , {j}] "))


os.system('cls')

# area de definir respostas


def mostrar_matriz():
    for i in range(0, 4):
        for j in range(0, 4):
            print(f'{matriz[i][j]:^5}', end='')
        print()


def diagonal_principal():
    for i in range(0, 4):
        for j in range(0, 4):
            if i == j:
                print(f'{matriz[i][j]:^5}', end='')
            else:
                print(f'{"":^5}', end='')
        print()


def triangulo_superior():
    for i in range(0, 4):
        for j in range(0, 4):
            if j > i:
                print(f"{matriz[i][j]:^5}", end='')
            else:
                print(f'{'':^5}', end='')
        print()


def triangulo_inferior():
    for i in range(0, 4):
        for j in range(0, 4):
            if j < i:
                print(f'{matriz[i][j]:^5}', end='')
            else:
                print(f'{'':^5}', end='')
        print()


# area do menu
resposta = 0
while resposta != 5:

    print("-=" * 9)
    print('[1] mostrar matriz')
    print('[2] diagonal principal')
    print('[3] triangulo superior')
    print('[4] triangulo inferior')
    print('[5] sair')
    resposta = int(input("DIGITE AQUI: "))
    match resposta:
        case 1:
            mostrar_matriz()
            str(input('precione enter para continuar'))
            os.system('cls')
        case 2:
            diagonal_principal()
            str(input('precione enter para continuar'))
            os.system('cls')
        case 3:
            triangulo_superior()
            str(input("precione enter para continuar "))
            os.system('cls')
        case 4:
            triangulo_inferior()
            str(input('precione enter para continuar'))
            os.system('cls')
