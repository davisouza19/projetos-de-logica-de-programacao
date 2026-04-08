import os
import time

os.system('cls')


while True: 
    try:
        peso = float(input("DIGITE SEU PESO: "))
        altura = float(input("DIGITE  SEU ALTURA: "))
        break
    except:
        print("Você só pode digitar números")
        str(input("Enter para continuar:"))
        os.system("cls")
imc =  peso/(altura ** 2)
min_peso = 18.5*(altura ** 2)
max_peso = 24.9*(altura ** 2)
print ("="*20)
if imc < 18.5:
    print ("abaixo do peso")
elif imc < 24.9:
    print ("peso adequado")
elif imc < 30:
     print ("sobrepeso")
else:
    print ("obesidade")
print ("-"*20)
print (f"SEU IMC: {imc:.4f}...")  
print (f"Sua faixa de peso ideal é entre {min_peso:.4f} e {max_peso:.4f}")

