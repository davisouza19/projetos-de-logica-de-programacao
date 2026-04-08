import os 
import random
import sys

os.system("cls")
aleatorio = random.randint(0, 100)
print ("JOGO DOS NUMEROS")
print ("="*20)
print ("ESCOLHA O MODO: ")
print ("""
[1] = facil
[2] = medio
[3] = dificil
 """)
resposta = int(input())
match resposta:
    case 1:
        print ("17 tentativas")
        for c in range (17):
            resposta2 = int(input(f"{c}º tentativa: "))
            if aleatorio == resposta2:
                print("VENCEU!!!!!")
                sys.exit()
            elif aleatorio > resposta2:
                print("+")
            else:
                print("-")
    
    case 2:
        print("10 tentativas")
        for c in range(10):
            resposta2 = int(input(f"{c}º tentativa: "))
            if resposta2 == aleatorio:
                print("VENCEU!!!!!!!")
                sys.exit()
            elif aleatorio > resposta2:
                print("+")
            else:
                print("-")
    case 3:
        print ("6 tentativas")
        for c in range(6):
            resposta2 = int(input(f"{c}º tentativa: "))
            if resposta2 == aleatorio:
                print("VENCEU!!!!!!!")
                sys.exit()
            elif aleatorio > resposta2:
                print("+")
            else:
                print("-")
        print (f"O numero era: {aleatorio}")


