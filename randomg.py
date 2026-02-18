import random
## Número random entre el 1 y el 100, incluyendo ambos extremos
numero = random.randint(1, 100)
print(f"Este es un número random entre el 1 y el 100 incluyendo los extremos {numero}")

## Número random entre el 1 y el 100 sin incluir los extremos
num2 = random.randrange(1, 100)
print(f"Este es un número random entre el 1 y el 100 sin incluir los extremos {num2}")

## Números aleatoríos con cierto patron, ej. 3
num3 = random.randrange(1, 100, 3)
print(f"Este es un número random entre el 1 y el 100 saltándo de 3 en 3 {num3}")

## Números decimales aleatorios
num4 = random.random()
print(f"Este es un número decimal aleatorio entre 1 y 0 {num4}")

## Número decimal aleatorio entre dos números
num5 = random.uniform(1,2.5)
print(f"Este es un número aleatorio con decimal entre 1 y 2.5 {num5}")

# Tenemos varias aplicaciones a esto, en primer lugar está el generar x cantidad de números aleatorios en cierto rango
print("6 números entre 1 y 100")
for i in range(6):
    print(random.randint(1,100))

# Podemos lanzar un dado también
def lanzar_dado():
    return random.randint(1, 6)
print(f"Salió {lanzar_dado()} en el dado")

# Podemos lanzar una moneda
def lanzar_moneda():
    return random.choice(["cara", "cruz"])
print(f"Salió {lanzar_moneda()} en la moneda")

# Podemos definir una lista y pedir un elemento random de esta
colores = ["red", "green", "yellow", "blue", "magenta", "cyan"]
print(f"El color elegido fu el: {random.choice(colores)}")

# Podemos también revolver una lista de objetos o números que tengamos
numeros = [1, 2, 3, 4, 5, 6]
random.shuffle(numeros)
print(f"El orden aleatorio de los números fue: {numeros}")

# Podemos mezclar y elegir a ciertos objetos de una lista, esto sirve para elegirlos sin repetición
nombres = ["Emilio", "Anna", "Alejandro"]
seleccionados = random.sample(nombres, 2)
print(f"Los dos seleccionados fueron: {seleccionados}")

