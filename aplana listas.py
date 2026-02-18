#def aplana(l:list):
    #def checar_lista(list_to_check):
        #if not list_to_check:
            #return list_to_check

        #lista_auxiliar = []
        #print(f"Procesando {list_to_check}")

        #if type(list_to_check) is list:
            #for element_auxiliar in list_to_check:
                #print(lista_auxiliar, element_auxiliar)
                #if isinstance(element_auxiliar, list):
                    #return checar_lista(element_auxiliar)
                #lista_auxiliar += [element_auxiliar]
            #print("fuera")
            #return lista_auxiliar


    #lista = []
    #for element in l:
        #print(element, type(element))
        #if type(element) is list:
            #lista+=checar_lista(element)
        #else:
           #lista+=[element]
    #return lista

#Problemas identificados en el código original:

#Return prematuro: Cuando checar_lista encuentra una sublista, hace return checar_lista(element_auxiliar),
#lo que termina la función inmediatamente y pierde todos los elementos posteriores.
#No acumula resultados recursivos: El resultado de la recursión no se acumula en lista_auxiliar.

#Soluciones aplicadas:

#Usar extend() en lugar de return: En lugar de hacer return cuando encuentra una sublista,
#usa lista_auxiliar.extend(checar_lista(element_auxiliar)) para agregar todos los elementos aplanados.
#Usar append() y extend(): Cambié lista += [element] por lista.append(element)
#y lista += checar_lista(element) por lista.extend(checar_lista(element)) para mayor eficiencia.

def aplana(l: list):
    def checar_lista(list_to_check):
        if not list_to_check:
            return list_to_check

        lista_auxiliar = []
        print(f"Procesando: {list_to_check}")

        if type(list_to_check) is list:
            for element_auxiliar in list_to_check:
                print(f"Lista auxiliar actual: {lista_auxiliar}, Elemento: {element_auxiliar}")

                if isinstance(element_auxiliar, list):
                    # En lugar de hacer return, extendemos la lista con el resultado
                    lista_auxiliar.extend(checar_lista(element_auxiliar))
                else:
                    lista_auxiliar.append(element_auxiliar)

            print(f"Lista final procesada: {lista_auxiliar}")
            return lista_auxiliar

        return list_to_check

    lista = []
    for element in l:
        if type(element) is list:
            lista.extend(checar_lista(element))
        else:
            lista.append(element)

    return lista

print(aplana([1,2,[[3,4,[5]],6],7]))