# Crearemos un programa que solucione sistemas de ecuaciones líneales mediante Gauss-Jordan.
#Empecemos con el caso más sencillo, un sistema de 2x2
print("Sistema de la forma:")
print(" a1*x + b1*y = c1")
print(" a2*x + b2*y = c2")

#Ingreso de datos
print("\nEcucación 1:")
a1 = float(input("Coeficiente de x: "))
b1 = float(input("Coeficiente de y: "))
c1 = float(input("Término independiente: "))

print("\nEcuación 2:")
a2 = float(input("Coeficiente de x: "))
b2 = float(input("Coeficiente de y: "))
c2 = float(input("Término independiente: "))

# Hacemos la matriz aumentada [A|b]
m = [
    [a1, b1, c1],
    [a2, b2, c2]
]

print("\nMatriz aumentada inicial:")
print(f"{m[0]}\n{m[1]}")

#solo en este caso
n = 2
def gauss_jordan(m, n):
    for i in range(n):
        pivote = m[i][i]

        if pivote == 0:
            print(f"Error: Pivote  0 en la fila {i+1}. El sistema puede no tener una solución unica.")
            return

        #Normalizamos la fila pivote:
        for k in range(n+1):
            m[i][k] /= pivote

        print(f"\n→ Paso: Normalizar fila {i + 1} (dividir entre {pivote})")
        print(f"{m[0]} \n {m[1]}")

        # Eliminar en las demás filas
        for j in range(n):
            if j != i:
                factor = m[j][i]
                for k in range(3):
                    m[j][k] -= factor * m[i][k]

                    print(f"→ Paso: Eliminar columna {i + 1} en fila {j + 1} (factor={factor})")
                    print(f"{m[0]} \n {m[1]}")

    x = m[0][2]
    y = m[1][2]

    print("\n=== SOLUCIÓN ===")
    print(f"  x = {x}")
    print(f"  y = {y}")

gauss_jordan(m, n)