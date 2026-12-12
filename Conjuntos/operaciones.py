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



        elif (self.operador.operador == "∩"): # interseccion

            lista2 = self.conjunto2.elementos # guardamos la referencia fuera del bucle para ir mas rapido

            for elemento in self.conjunto1.elementos: # iteramos 

                if (elemento in lista2): # miramos si esta el elemento con in, si esta lo añadimos con append

                    conjunto_resultado.append(elemento)



        elif (self.operador.operador == "-"): # misma logica que la interseccion pero con not in

            lista2 = self.conjunto2.elementos 

            for elemento in self.conjunto1.elementos: 
            
             if (elemento not in lista2): 
            
                conjunto_resultado.append(elemento)


        

        elif(self.operador.operador == "Δ"):

            # esto es igual a (A - B) U (B - A) directo sobre la lista resultado 
            lista1 = self.conjunto1.elementos

            lista2 = self.conjunto2.elementos

            for elemento in lista1: # A - B

                if (elemento not in lista2):

                    conjunto_resultado.append(elemento)

            for elemento in lista2: # B - A

                if (elemento not in lista1):

                    conjunto_resultado.append(elemento)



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

        lista1 = self.conjunto1.elementos

        lista2 = self.conjunto2.elementos

        es_subconjunto = 1 # asumimos que si es subconjunto hasta que un elemento falle

        for elemento in lista1: # vamos elemento in elemento

            if (elemento not in lista2): # si un solo elemento no esta, ya no es subconjunto y salimos al instante
                
                es_subconjunto = 0
                break


        if (self.subconjunto.operador == "⊆"): # dependiendo de el operador se devuelve un valor u otro

            return es_subconjunto # devuelve 0 o 1

        elif (self.subconjunto.operador == "⊈"):

            return 1 - es_subconjunto # misma logica que se uso para la negacion