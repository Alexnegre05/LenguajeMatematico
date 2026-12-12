
from check_parentesis import Parentesis, limpiar_parentesis, comprovar_parentesis

from Conjuntos.modelos import Operador, Comparadores, Conjunto, Conjunto_General, Pertenencia, Elemento

from Conjuntos.operaciones import OperacionConjunto, OperacionPertenencia, OperacionSubconjunto

class Check():
  

  def check(self): # función que comprueba si el array es correcto; devolverá 0 si no lo es y 1 si está todo correcto
 
     
    limpiar_parentesis(self.array)
     
    length = len(self.array)
 
    if (length == 0): # Una expresión vacía tras limpiarla no es válida
       
        return 0

    for i in range(0, len(self.array)): # mirmos si el array esta conformado por solo elementso del conjunto

      if (isinstance(self.array[i], Conjunto) == False and isinstance(self.array[i], Elemento) == False and isinstance(self.array[i], Comparadores) == False and isinstance(self.array[i], Conjunto_General) == False and isinstance(self.array[i], Operador) == False and isinstance(self.array[i], Pertenencia) == False and isinstance(self.array[i], Parentesis) == False):

        return 0

    if (length == 1): # si la longitud es solo 1, si es conjunto devolvemos 1, es posible tener solo A, pero si es otra cosa return 0

      if (isinstance(self.array[0], Conjunto)):

        return 1

      else:
      
       return 0

    for i in range(0, len(self.array)): # vamos a mirar casos de no tener 2 operadores seguidos y cosas similares

      if (i != len(self.array) - 1): # para evitar el caso de que al hacer i + 1 pete

        if ((isinstance(self.array[i], Operador) == True or isinstance(self.array[i], Comparadores) == True or isinstance(self.array[i], Pertenencia) == True)and (isinstance(self.array[i+1], Operador) == True or isinstance(self.array[i+1], Pertenencia) == True or isinstance(self.array[i+1], Comparadores) == True)):

          return 0

        elif (isinstance(self.array[i], Parentesis) == True and self.array[i].parentesis == ")" and isinstance(self.array[i + 1], Conjunto) == True):

          return 0 # caso (A U B) C 

    for i in range(0, len(self.array)): # dentro de un parentesis no se puede dar que haya un elemento junto con un operador que no sea el pertenece

      necesitamos_return = 0 # variable para saber si al final ponemos o no un return 

      encontrar_elemento = 0 

      encontrar_operador = 0

      contador = 0

      vueltas = -1

      if (isinstance(self.array[i], Parentesis) == True and self.array[i].parentesis == "("):

        vueltas = 0

        for j in range(i + 1, len(self.array)): # buscamos dentro de el parentesis si se puede dar esto, hay que mirar a partir de la siguiente posicion

          vueltas = vueltas + 1

          if (isinstance(self.array[j], Parentesis) == True and self.array[j].parentesis == ")"): # si es el de cierre salimos de aqui

            break

          if (isinstance(self.array[j], Parentesis) == True and self.array[j].parentesis == "("): # si hay otro parentesis abierto cerramos el segundo bucle

            break
          
          if (isinstance(self.array[j], Elemento) == True): # si hay un elemento dentro

            encontrar_elemento = 1

          if (isinstance(self.array[j], Pertenencia) == False): # si nunca encuentras un pertenece

            contador = contador + 1


        if ((vueltas  - 1)== contador and vueltas != 0): # el vueltas  -1 es por la vuelta de el ")" final

            encontrar_operador = 1

            if (encontrar_operador == encontrar_elemento == 1):

                necesitamos_return = 1 # necesitamos el return

        if (necesitamos_return == 1): # si es necesario el return 

          return 0


    # ahora de operadores no puedes empezar con un operador o finalizar con otro

    if (isinstance(self.array[0], Operador) == True or isinstance(self.array[0], Comparadores) == True or isinstance(self.array[0], Pertenencia) == True):

      return 0

    if (isinstance(self.array[length - 1], Operador) == True or isinstance(self.array[length - 1], Comparadores) == True or isinstance(self.array[length - 1], Pertenencia) == True):

      return 0

    # no puede haber parentesis operador

    for i in range(0, len(self.array)):


      if (i != (len(self.array) - 1)): # quitamos el ultimo elememto para que no haya un desbordamiento con i + 1
        
        if (isinstance(self.array[i], Parentesis) == True and self.array[i].parentesis == "(" and (isinstance(self.array[i + 1], Operador) == True or isinstance(self.array[i + 1], Comparadores) == True or isinstance(self.array[i + 1], Pertenencia) == True)):

            return 0

      if (isinstance(self.array[i], Pertenencia)):
        

        for j in range(0, i): # buscamos si antes de Pertenencia aparece un subconjunto si lo hace return 0 

          if (isinstance(self.array[j], Comparadores) == True): # si hay un comparador

            if (self.array[j].operador == "⊆" or self.array[j].operador == "⊈"):

              return 0

        for j in range(i + 1, len(self.array)): # misma jugada pero hacia adelante 
      
              if (isinstance(self.array[j], Comparadores) == True): # si hay un comparador
      
                if (self.array[j].operador == "⊆" or self.array[j].operador == "⊈"):
      
                  return 0

        # si tenemos una pertenene entonces delante solo puede haber o parentesis o un conjunto y el parentesis no es )

        if (isinstance(self.array[i+1], Conjunto) == False and (isinstance(self.array[i + 1], Parentesis) == False or (isinstance(self.array[i + 1], Parentesis) == True and self.array[i + 1].parentesis == ")"))):

          return 0

      if (isinstance(self.array[i], Comparadores) == True or isinstance(self.array[i], Operador) == True):

        if (i != 0): # no puede haber un elemento antes de el operador o comparador el i != 0 para que no pete

          if (isinstance(self.array[i - 1], Elemento) == True):

            return 0

        if (i != len(self.array) - 1):

          if (isinstance(self.array[i + 1], Elemento) == True):

            return 0



          



          


class expresion(Check): # clase que usamos para definir cuándo estamos trabajando con múltiples proposiciones y operaciones


  def __init__(self, array):

    # 1. Comprobamos si el array es nulo o está completamente vacío
    if (array is None or len(array) == 0):

      raise Exception("No hay suficientes elementos en la expresion")

    # 3. Si no está vacío y no termina en operador, ¡es válido! (ya mida 1, 2 o más elementos)
    else:
      self.array = array
