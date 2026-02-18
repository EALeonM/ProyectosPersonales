# El objetivo de "aplana" es que dada una lista anidada de forma rara, nos dé una lista completa
# Ej. [1[[2,3[4],5]6]]


def aplana_simple(l: list):

    lista_aplanada = []

    for elemento in l:

        if isinstance(elemento, list):
            # Recursión para aplanar sublistas
            lista_aplanada.extend(aplana_simple(elemento))

        else:
            lista_aplanada.append(elemento)

    return lista_aplanada

print(aplana_simple([1,2,[[3,4,[5]],6],7]))
