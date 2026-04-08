import os
os.system("cls")

posicoes = [1, 2,  3, 4, 5, 6, 7, 8, 9, 10] # lista
def topo ():   #topo 
    os.system("cls")
  
    for c in range (10):
        if posicoes[c] == 0: 
            print (f" [ B {c+1} ] ", end='')
        else:
            print (" [------] ", end='')
    print()
    print("-"*90)  #fim topo

for c in range (10): #todos recebem 0
    posicoes[c] = 0
continuar = "s"
while continuar != "n":
    topo()
    resposta_reserva = int(input("Reservar cadeira B ")) #lendo lugar
    if (resposta_reserva < 1) or (resposta_reserva > 10): #resposta 1 10
        print("Resposta invalida")
        enter = str(input("ENTER para continuar"))
        topo()
    elif posicoes[resposta_reserva-1] == 1: #lugar ocupado
        print ("LOCAL JA OCUPADO")
        enter = str(input("ENTER para continuar"))
        topo()
    elif posicoes[resposta_reserva-1] == 0: #reserva feita
        posicoes[resposta_reserva-1] = 1
        print("RESERVA FEITA")


    continuar = str(input("Quer continuar? [S/N]"))
    topo()