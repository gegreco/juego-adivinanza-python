

import random


numero_secreto = random.randint(0,100)
adivinado = False

print("Bienvenido al juego de adivinar el numero secreto")

while not adivinado:
    entrada = input("Introduce un número del 1 al 99: ")
    numero = int(entrada)

    if numero == numero_secreto:
        print("Felicitaciones, adivinaste el número")

    elif numero < numero_secreto:
        print("El numero es mayor")
    else:
        print("El numero es menor")
