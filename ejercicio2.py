
# Ejercicio 2
# Juego de adivinanza

from random import randint


# Ingreso de rango


limite_inferior = int(input("Ingrese límite inferior: "))
limite_superior = int(input("Ingrese límite superior: "))

# Validación simple
while limite_inferior >= limite_superior:
    print("El límite inferior debe ser menor al superior.")

    limite_inferior = int(input("Ingrese límite inferior: "))
    limite_superior = int(input("Ingrese límite superior: "))


# Generación número aleatorio


numero = randint(limite_inferior, limite_superior)



# Ajuste para que sea par

if numero % 2 != 0:

    if numero + 1 <= limite_superior:
        numero += 1
    else:
        numero -= 1


# INTENTO 1


intento1 = int(input("Intente adivinar: "))

if intento1 == numero:
    print("Felicitaciones, adivinó en el primer intento.")

else:

    if intento1 < numero:
        print("El número es mayor.")
    else:
        print("El número es menor.")

    
    # INTENTO 2
  

    intento2 = int(input("Intente de nuevo: "))

    if intento2 == numero:
        print("Felicitaciones, adivinó en su segundo intento.")

    else:

        if intento2 < numero:
            print("El número es mayor.")
        else:
            print("El número es menor.")

       
        # Pista
        

        distancia1 = abs(numero - intento1)
        distancia2 = abs(numero - intento2)

        print("Te daré una pista:")

        if distancia1 < distancia2:
            print(f"El número que buscas está más cerca de {intento1} que de {intento2}")

        elif distancia2 < distancia1:
            print(f"El número que buscas está más cerca de {intento2} que de {intento1}")

        else:
            print("Ambos intentos estuvieron igual de cerca.")

       
        # INTENTO 3

        intento3 = int(input("Intente la última vez: "))

        if intento3 == numero:
            print("Felicitaciones, pudiste adivinar.")

        else:
            print("Perdiste.")
            print("El número era:", numero)