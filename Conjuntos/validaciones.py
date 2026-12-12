
from check_parentesis import Parentesis, limpiar_parentesis, comprovar_parentesis

from Conjuntos.modelos import Operador, Comparadores, Conjunto, Conjunto_General, Pertenencia, Elemento

from Conjuntos.operaciones import OperacionConjunto, OperacionPertenencia, OperacionSubconjunto

from mi_ast import AST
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


    for i in range(0, len(self.array) - 1): # revisar que no haya dos conjuntos a la vez o dos elementso a la vez

      if ((isinstance(self.array[i], Conjunto) == True or isinstance(self.array[i], Elemento) == True) and (isinstance(self.array[i + 1], Conjunto) == True or isinstance(self.array[i + 1], Elemento) == True)):

        return 0

    # revisamos que no pase que en una pertenencia el elemento de antes no sea un elemento, empezamos con 1 porque ya hemso mirado que el primer elemento no sera una pertenencia
    for i in range(1, len(self.array)): 

      if (isinstance(self.array[i], Pertenencia) == True):

        if (isinstance(self.array[i - 1], Elemento) == False):

          return 0

    # si aparece una vez pertenencia no puede volver a salir

    for i in range(1, len(self.array)):

      if (isinstance(self.array[i], Pertenencia) == True):

        for j in range(i + 1, len(self.array)): # i + 1 para no ver el mismo elemento otar vez

          if (isinstance(self.array[j], Pertenencia) == True):

            return 0

    # casos con parentesis

    for i in range(0, len(self.array) - 1):

      if ((isinstance(self.array[i], Conjunto) == True or isinstance(self.array[i], Elemento) == True) and (isinstance(self.array[i + 1], Parentesis) == True and self.array[i + 1].parentesis == "(")):

        return 0

      if ((isinstance(self.array[i], Operador) == True or isinstance(self.array[i], Pertenencia) == True or isinstance(self.array[i], Comparadores) == True) and (isinstance(self.array[i + 1], Parentesis) == True and self.array[i + 1].parentesis == ")")):

        return 0


      if ((isinstance(self.array[i], Parentesis) == True and self.array[i].parentesis == "(") and (isinstance(self.array[i + 1], Parentesis) == True and self.array[i + 1].parentesis == ")")): # caso ()

        return 0

      if ((isinstance(self.array[i], Parentesis) == True and self.array[i].parentesis == ")") and (isinstance(self.array[i + 1], Parentesis) == True and self.array[i + 1].parentesis == "(")): # caso )( sin nada en el medio
      
        return 0

      if (isinstance(self.array[i], Parentesis) == True and self.array[i].parentesis == ")" and (isinstance(self.array[i + 1], Conjunto) == True or isinstance(self.array[i + 1], Elemento) == True)):

          return 0


    for i in range(0, len(self.array)): # comprobamos los casos de paréntesis

      if (isinstance(self.array[i], Parentesis) == True):

        # 1. Evitamos error si i == 0 (valor_anterior no existe aún)
        val_ant = self.array[i - 1] if i > 0 else None

        ant_parentesis = isinstance(val_ant, Parentesis) if i > 0 else False

        ant_operando = (isinstance(val_ant, Conjunto) == True or isinstance(val_ant, Elemento) == True) if i > 0 else False

        ant_operador = (isinstance(val_ant, Operador) == True or isinstance(val_ant, Comparadores) == True or isinstance(val_ant, Pertenencia) == True) if i > 0 else False

        # 2. Elegimos qué variable pasar como 'anterior' según el tipo de paréntesis
        es_invalido_anterior = ant_operando if self.array[i].parentesis == "(" else ant_operador

        # 3. Llamamos manteniendo exactamente tu orden de argumentos y pasando los objetos enteros
        valor = comprovar_parentesis(True, self.array[i], val_ant, ant_parentesis, i, length, es_invalido_anterior)

        if (valor == 0):
          
          return 0

    # si aparece una vez comparadores no puede volver a salir ni estar dentro de parentesis
    contador_comparadores = 0

    profundidad = 0

    for i in range(0, len(self.array)):

      if (isinstance(self.array[i], Parentesis) == True):

        if (self.array[i].parentesis == "("):
          
          profundidad = profundidad + 1

        else:
          
          profundidad = profundidad - 1

      if (isinstance(self.array[i], Comparadores) == True):

        contador_comparadores = contador_comparadores + 1

        if (contador_comparadores > 1 or profundidad > 0):
          return 0


    for i in range(0, len(self.array)): # miramos que no haya un pertenece dentro de un parentesis

      if (isinstance(self.array[i], Parentesis) == True and self.array[i].parentesis== "("):

        for j in range(i + 1, len(self.array)):

          if (isinstance(self.array[j], Pertenencia) == True or isinstance(self.array[j], Comparadores) == True):

            return 0

          if (isinstance(self.array[j], Parentesis) == True and self.array[j].parentesis== ")"):
            break

    return 1


      



          



          


class expresion(Check): # clase que usamos para definir cuándo estamos trabajando con múltiples proposiciones y operaciones


  def __init__(self, array):

    # 1. Comprobamos si el array es nulo o está completamente vacío
    if (array is None or len(array) == 0):

      raise Exception("No hay suficientes elementos en la expresion")

    # 3. Si no está vacío y no termina en operador, ¡es válido! (ya mida 1, 2 o más elementos)
    else:
      self.array = array





  # función que evalúa un nodo del AST y calcula un valor
  def evaluar_nodo(self, node):

    if (node is None): # si es nulo devolvemos nulo
      return None

    # creamos estas variables para que no se tenga que estar llamando todo el rato
    derecha = node.nodo_derecha

    izquierda = node.nodo_izquierda
    
    central = node.nodo_central

    # este if es para el caso en el que tenemos el final de una rama del árbol (Conjunto o Elemento)
    if (derecha is None and izquierda is None):

      return central

    # si es un operador evaluamos la izquierda y la derecha en la función
    right = self.evaluar_nodo(derecha)
    
    left = self.evaluar_nodo(izquierda)

    # ahora que sabemos que tenemos un operador, elegimos cuál de las 3 clases de operación usar
    if (isinstance(central, Operador) == True):

      operation = OperacionConjunto(left, central, right)

    elif (isinstance(central, Pertenencia) == True):

      operation = OperacionPertenencia(left, central, right)

    elif (isinstance(central, Comparadores) == True):

      operation = OperacionSubconjunto(left, central, right)

    result = operation.resultado()

    # devolvemos directamente el resultado (será un Conjunto si fue Operador, o 1/0 si fue Pertenencia/Comparadores)
    return result



  def evaluar(self): # función que evalúa la expresión después de haber comprobado que la sintaxis es correcta

    value = self.check()

    if (value == 0):
      raise Exception("Se ha introducido una expresion erronea")
    
    else:

      ast = AST(None)
      tree = ast.crear_ast(self.array, "operador", "parentesis")

      result = self.evaluar_nodo(tree)

      return result # devolvemos el Conjunto resultante o el 1/0
