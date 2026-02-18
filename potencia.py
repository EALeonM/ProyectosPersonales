def potencia(l):
    if not l:
        return [[]]
    temp_list = []
    for element in potencia(l[1:]):
        temp_element = element.copy()
        temp_element.append(l[0])
        temp_list.append(temp_element)
    print(temp_list)
    return temp_list+potencia(l[1:])

if __name__ == "__main__":
    print(potencia([1,2,3]))