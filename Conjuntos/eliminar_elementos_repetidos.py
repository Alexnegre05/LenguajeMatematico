# archivo exclusiovo de conjuntos donde solo hay una funcion que se usa mucho y que elimina repetidos

def eliminar_repetidos(elementos):

    lista_limpia = [] # lista donde se guarda los no duplicados

    for elemento in elementos: # eliminamos elementos duplicados

        if elemento not in lista_limpia:

            lista_limpia.append(elemento)

        

    return lista_limpia # devolvemos la lista