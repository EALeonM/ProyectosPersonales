# Ahora jugaremos un juego usando los números random
import random

def juego_de_adivinanza():
    numero_secreto = random.randint(1, 500)
    intentos = 0
    max_intentos = 15

    print("===JUEGO DE ADIVINANZA===")
    print("Intenta adivinar el número secreto")
    print(f"tienes {max_intentos} intentos para lograrlo")

    while intentos <= max_intentos:
        try:
            adivinanza = int(input(f"Intento {intentos + 1}/{max_intentos} - Tu número: "))
            intentos += 1

            if adivinanza == numero_secreto:
                print(f"Correcto! El número secreto era {adivinanza}")
                print(f"Lo adivinaste en {intentos} intentos")
                break # Para salir del bucle cuando el jugador gane
            elif adivinanza > numero_secreto:
                diferencia = adivinanza - numero_secreto
                if diferencia <= 10:
                    print("Muy cerca, pero estás arriba del número")
                else:
                    print("Muy alto, intenta un número más chico")
            else:
                diferencia = numero_secreto - adivinanza
                if diferencia <= 10:
                    print("Muy cerca, pero te quedaste abajo del número")
                else:
                    print("Muy bajo! Intenta un número más alto")
        except ValueError:
            print("Por favor ingrese un número válido")
            continue # No se cuenta este como intento
    else: # Se aplica cuando el while acaba sin el break
        print(f"Se te acabaron los intentos, el número secreto era: {numero_secreto}")

    jugar_otra_vez = input("\n¿Quieres jugar vez? (y/n): ").lower()
    if jugar_otra_vez == "y":
        juego_de_adivinanza()

juego_de_adivinanza()

