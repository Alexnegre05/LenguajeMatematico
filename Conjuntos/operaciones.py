from Conjuntos.modelos import Conjunto_General, Conjunto, Operador, Pertenencia

# necesitamos dos clases, una para la operacion con la pertenencia y otra la que es los otros operadores
class OperacionPertenencia(Conjunto_General):
    
    __slots__ = ("elemento", "conjunto", "pertenencia")

    def __init__(self, elemento, pertenencia, conjunto):

        if (isinstance(conjunto, Conjunto) == False): # si lo que recibes no es un conjunto

            raise Exception("introduce un conjunto")

        if (isinstance(pertenencia, Pertenencia) == False): # si lo que recibes no es un coperador de pertenencia

            raise Exception("introduce un operador de pertenencia")

        # ponemos los atributos
        self.elemento = elemento

        self.conjunto = conjunto

        self.pertenencia = pertenencia


    def resultado(self):

        # esto solo devuelve 1 o 0 
        elementos_conjunto = self.conjunto.elementos

        if (self.elemento in elementos_conjunto): # si esta en la lista 

            if (self.pertenencia.pertenece == "∈"): # dependiendo de si quiere mirar si algoe sta o no esta se devuelve una u otra cosa

                return 1
            
            else:
                return 0

        else:

            if (self.pertenencia.pertenece == "∈"):
                return 0
            
            else:
                return 1


class OperacionConjunto(Conjunto_General):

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