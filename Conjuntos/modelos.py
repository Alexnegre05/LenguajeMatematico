from Conjuntos.eliminar_elementos_repetidos import eliminar_repetidos

class Conjunto_General(): # clase general que sirve como controlador y etsa vacia

    __slots__ = ()

    pass

class Conjunto(Conjunto_General): 

    __slots__ = ("nombre", "elementos")

    def __init__(self, nombre, elementos):

        self.nombre = nombre
        
        lista_limpia = eliminar_repetidos(elementos)


        # al final la lista de elementos sera la nueva lista limpia

        self.elementos = lista_limpia
            



    def __str__(self): # cada vez que alguien haga print en un conjunto

        return f"{self.nombre} = {{{self.elementos}}}" # necesitamos 3 llaves 1 para el f string otra para indicar que printee {} y otra para indicarle 
    # que seguimos en f string





class Elemento(Conjunto_General):
   
  __slots__ = ("elemento")

  def __init__(self, elemento):

      self.elemento = elemento

  def __str__(self):
               
    return str(self.elemento)


  
   
class Pertenencia(Conjunto_General):

    __slots__ = ("operador",)

    def __init__(self, pertenece):

        if (pertenece in ("∈", "∉")): # comprueba si el pretenece es valido

           self.operador = pertenece

        else:
           raise Exception("el operador no es valido")
     
     
    def __str__(self):
            
      return self.operador


class Comparadores(Conjunto_General):
  
   
  __slots__ = ("operador",)

  def __init__(self, subconjunto):

    if(subconjunto in ("⊆", "⊈")):  # comprueba si el operador es válido
      self.operador = subconjunto

    else:
      raise Exception("el operador no es valido")


  def __str__(self):
       
    return self.operador




class Operador(Conjunto_General):

  __slots__ = ("operador",)

  def __init__(self, operador):

    if(operador in ("∪", "∩", "-", "Δ")):  # comprueba si el operador es válido
      self.operador = operador

    else:
      raise Exception("el operador no es valido")


  def __str__(self):
       
    return self.operador


    
   