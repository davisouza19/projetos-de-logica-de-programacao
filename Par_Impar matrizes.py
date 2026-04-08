import os
os.system('cls')

matrizes = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for l in range(0, 3):
    for c in range(0, 3):
        matrizes[l][c] = int(input("digite os valores de cada matris: "))

for l in range(0, 3):
    for c in range(0, 3):
        if matrizes[l][c] % 2 == 0:
            print(f'[{matrizes[l][c]:^5}]', end='')
        else:
            print(f' {matrizes[l][c]:^5} ', end='')
    print()
