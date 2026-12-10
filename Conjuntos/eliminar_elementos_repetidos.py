# archivo exclusiovo de conjuntos donde solo hay una funcion que se usa mucho y que elimina repetidos

def eliminar_repetidos(elementos):


    repite_elemento = 0 # variable para saber si un elemento esta o no repetido 

    lista_limpia = [] # lista donde se guarda los no duplicados

    for i in range(0, len(elementos)): # eliminamos elementos duplicados

        for j in range(0, len(elementos)): 

            if (elementos[i] == elementos[j] and i != j and j < i): # se repite elemento, 

                # el j < i es para solo mirar si hay duplicado de los elementos anteriores

                repite_elemento = 1

        if (repite_elemento == 1):

            repite_elemento = 0

        else:
            lista_limpia.append(elementos[i]) # si no se repite se añade

    return lista_limpia # devolvemos la lista