from Conjuntos.modelos import Conjunto_General, Conjunto, Operador, Pertenencia, Comparadores, Elemento
from Conjuntos.eliminar_elementos_repetidos import eliminar_repetidos

# necesitamos tres clases, una para la operacion con la pertenencia, para la de subconjuntos y otra la que es los otros operadores

class OperacionPertenencia(Conjunto_General):
    
    __slots__ = ("elemento", "pertenencia", "conjunto")

    def __init__(self, elemento, pertenencia, conjunto):

        if (isinstance(conjunto, Conjunto) == False): # si lo que recibes no es un conjunto

            raise Exception("introduce un conjunto")

        if (isinstance(pertenencia, Pertenencia) == False): # si lo que recibes no es un coperador de pertenencia

            raise Exception("introduce un operador de pertenencia")

        if (isinstance(elemento, Elemento) == False):

            raise Exception("introduce un elemento")

        # ponemos los atributos
        self.elemento = elemento

        self.conjunto = conjunto

        self.pertenencia = pertenencia


    def resultado(self):

        # esto solo devuelve 1 o 0 
        elementos_conjunto = self.conjunto.elementos

        if (self.elemento.elemento in elementos_conjunto): # si esta en la lista 

            if (self.pertenencia.operador == "∈"): # dependiendo de si quiere mirar si algoe sta o no esta se devuelve una u otra cosa

                return 1
            
            else:
                return 0

        else:

            if (self.pertenencia.operador == "∈"):
                return 0
            
            else:
                return 1





class OperacionConjunto(Conjunto_General): # para la clase operacion

    __slots__ = ("conjunto1", "operador", "conjunto2")

    def __init__(self, conjunto1, operador, conjunto2):

        if (isinstance(conjunto1, Conjunto) == False): # comprovamos que realmente sea un conjunto...

            raise Exception("El primer elemento no es un conjunto")

        if (isinstance(operador, Operador) == False):
            raise Exception ("no hay un operador donde toca")

        if (isinstance(conjunto2, Conjunto) == False):
        
            raise Exception("El segundo elemento no es un conjunto")

        # ponemos los atributos
        self.conjunto1 = conjunto1

        self.operador = operador

        self.conjunto2 = conjunto2


    def resultado(self):


        conjunto_resultado = [] # aqui guardaremos el conjunto final

        if (self.operador.operador == "∪"): # union

            conjunto_resultado.extend(self.conjunto1.elementos) # si es union solo hay que hacer extend de los dos conjuntos

            conjunto_resultado.extend(self.conjunto2.elementos)

            # .append tendrias ([lista1, lista2]) con extend es [lista1 + lista2]
            # y eliminar repetidos

            conjunto_resultado = eliminar_repetidos(conjunto_resultado)



        elif(self.operador.operador == "∩"): # interseccion

            for i in range(0, len(self.conjunto1.elementos)):# iteramos las dos listas

                esta_elemento = 0

                for j in range(0, len(self.conjunto2.elementos)):

                    if (self.conjunto1.elementos[i] == self.conjunto2.elementos[j]): # si esta el elemento pone esta_elemento = 1

                        esta_elemento = 1

                if (esta_elemento == 1): # si esta el elemento lo añade

                    conjunto_resultado.append(self.conjunto1.elementos[i])

            conjunto_resultado = eliminar_repetidos(conjunto_resultado) # por si acaso eliminamos repetidos



        elif (self.operador.operador == "-"):

            for i in range(0, len(self.conjunto1.elementos)): # miramos todos los elementso de el primer conjunto que no estan en el segundo

                esta_elemento = 0

                for j in range(0, len(self.conjunto2.elementos)):

                    if (self.conjunto1.elementos[i] == self.conjunto2.elementos[j]): # si esta el elemento pone esta_elemento = 1

                        esta_elemento = 1

                if (esta_elemento == 0): # si se queda como 0 es decir no sale 

                    conjunto_resultado.append(self.conjunto1.elementos[i])


        

        elif(self.operador.operador == "Δ"):

            # esto es igual a (A-B) U (B-A) reutilizamos lo de antes
            diferencia_1 = OperacionConjunto(self.conjunto1, Operador("-"), self.conjunto2).resultado()

            diferencia_2 = OperacionConjunto(self.conjunto2, Operador("-"), self.conjunto1).resultado()

            conjunto_resultado = OperacionConjunto(diferencia_1, Operador("∪"), diferencia_2).resultado().elementos # como esto te devuelve un conjunto queremos el valor de eso
            # lo queremos porque al final hacemos en la ultima linea conjunto_final = Conjunto(conjunto_resultado)



        conjunto_final = Conjunto("resultado", conjunto_resultado)
        return conjunto_final








class OperacionSubconjunto(Conjunto_General):

    __slots__ = ("conjunto1", "subconjunto", "conjunto2")

    def __init__(self, conjunto1, subconjunto, conjunto2):

        if (isinstance(conjunto1, Conjunto) == False): # comprovamos que realmente sea un conjunto...

            raise Exception("El primer elemento no es un conjunto")

        if (isinstance(subconjunto, Comparadores) == False):
            raise Exception ("no hay un operador donde toca")

        if (isinstance(conjunto2, Conjunto) == False):
        
            raise Exception("El segundo elemento no es un conjunto")

        # ponemos los atributos
        self.conjunto1 = conjunto1

        self.subconjunto = subconjunto

        self.conjunto2 = conjunto2


    def resultado(self):


        if(self.subconjunto.operador == "⊆"):
        
            contador = 0 # si esta el elemento de el primer conjunto en el segundo todas las veces es que es subconjunto
            
            # devolvemos 1 si se cumple 0 en caso contrario

            for i in range(0, len(self.conjunto1.elementos)): # miramos todos los elementso de el primer conjunto que no estan en el segundo
            

                for j in range(0, len(self.conjunto2.elementos)):

                    if (self.conjunto1.elementos[i] == self.conjunto2.elementos[j]): # si esta el elemento pone esta_elemento = 1

                        contador = contador + 1

            if (contador == len(self.conjunto1.elementos)):

                return 1

            else:
                return 0

        elif(self.subconjunto.operador == "⊈"):
        
            contador = 0 # si esta el elemento de el primer conjunto en el segundo todas las veces es que es subconjunto
            
            # devolvemos 1 si no se cumple 0 en caso contrario

            for i in range(0, len(self.conjunto1.elementos)): # miramos todos los elementso de el primer conjunto que no estan en el segundo
            

                for j in range(0, len(self.conjunto2.elementos)):

                    if (self.conjunto1.elementos[i] == self.conjunto2.elementos[j]): # si esta el elemento pone esta_elemento = 1

                        contador = contador + 1

            if (contador == len(self.conjunto1.elementos)):

                return 0

            else:
                return 1