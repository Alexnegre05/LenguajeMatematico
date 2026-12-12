
from check_parentesis import Parentesis, limpiar_parentesis, comprovar_parentesis

from Conjuntos.modelos import Operador, Comparadores, Conjunto, Conjunto_General, Pertenencia, Elemento

from Conjuntos.operaciones import OperacionConjunto, OperacionPertenencia, OperacionSubconjunto

from mi_ast import AST

class Check():


  
  __slots__ = ("array",)


  def check(self): # función que comprueba si el array es correcto; devolverá 0 si no lo es y 1 si está todo correcto

    limpiar_parentesis(self.array)

    length = len(self.array)

    if (length == 0): # Una expresión vacía tras limpiarla no es válida
      
      return 0

    if (length == 1): # si la longitud es solo 1, solo es válido si es Conjunto
      
      if (isinstance(self.array[0], Conjunto) == True):

        return 1
      
      else:
        return 0

    contador_booleanos = 0 # cuenta cuantos ∈, ∉, ⊆, ⊈ aparecen en total

    profundidad_parentesis = 0 # controla si estamos dentro de '(' ... ')'

    for i, valor_actual in enumerate(self.array):

      es_conjunto = isinstance(valor_actual, Conjunto)

      es_elemento = isinstance(valor_actual, Elemento)

      es_operador = isinstance(valor_actual, Operador)

      es_pertenencia = isinstance(valor_actual, Pertenencia)

      es_comparador = isinstance(valor_actual, Comparadores)

      es_parentesis = isinstance(valor_actual, Parentesis)

      es_cualquier_operador = (es_operador == True or es_pertenencia == True or es_comparador == True)

      es_cualquier_operando = (es_conjunto == True or es_elemento == True)

      # 1. Comprobamos que solo haya elementos válidos de Conjuntos o Paréntesis
      if (es_cualquier_operando == False and es_cualquier_operador == False and es_parentesis == False):
        return 0

      # Guardamos info del elemento anterior solo si i > 0
      if (i > 0):
        valor_anterior = self.array[i - 1]

        ant_conjunto = isinstance(valor_anterior, Conjunto)

        ant_elemento = isinstance(valor_anterior, Elemento)

        ant_operador = isinstance(valor_anterior, Operador)

        ant_pertenencia = isinstance(valor_anterior, Pertenencia)

        ant_comparador = isinstance(valor_anterior, Comparadores)

        ant_parentesis = isinstance(valor_anterior, Parentesis)

        ant_cualquier_operador = (ant_operador == True or ant_pertenencia == True or ant_comparador == True)

        ant_cualquier_operando = (ant_conjunto == True or ant_elemento == True)

      else:

        valor_anterior = None

        ant_conjunto = ant_elemento = ant_operador = ant_pertenencia = ant_comparador = ant_parentesis = False

        ant_cualquier_operador = ant_cualquier_operando = False

      # --- REGLAS DE OPERANDOS (Conjunto o Elemento) ---
      if (es_cualquier_operando == True):

        # Evita dos operandos seguidos (A B, 3 A, A 3, 3 4) o operando tras ')'
        if (ant_cualquier_operando == True or (ant_parentesis == True and valor_anterior.parentesis == ")")):
          return 0

        # Si es Elemento: no puede ir tras Operador/Comparador (ej: A ∪ 3, A ⊆ 3) ni al final

        if (es_elemento == True):
          
          if (i == length - 1 or ant_cualquier_operador == True):
            return 0

      # --- REGLAS DE OPERADORES (Operador, Pertenencia, Comparadores) ---

      elif (es_cualquier_operador == True):

        # No puede ir al inicio, al final, tras otro operador ni tras '('
        if (i == 0 or i == length - 1 or ant_cualquier_operador == True or (ant_parentesis == True and valor_anterior.parentesis == "(")):
          
          return 0

        # Si es Pertenencia o Comparador: no puede repetirse ni estar dentro de paréntesis
        if (es_pertenencia == True or es_comparador == True):
          
          contador_booleanos = contador_booleanos + 1
          
          if (contador_booleanos > 1 or profundidad_parentesis > 0):
            return 0

        # Si es Pertenencia (∈, ∉): antes debe haber Elemento y delante Conjunto o '('
        if (es_pertenencia == True):
          
          if (ant_elemento == False):

            return 0
          
          siguiente = self.array[i + 1]

          if (isinstance(siguiente, Conjunto) == False and (isinstance(siguiente, Parentesis) == False or siguiente.parentesis == ")")):
            
            return 0

        # Si es Operador o Comparador: antes no puede haber Elemento (ej: 3 ∪ A, 3 ⊆ A)
        else:
          
          if (ant_elemento == True):
            
            return 0

      # --- REGLAS DE PARÉNTESIS ---
      elif (es_parentesis == True):

        if (valor_actual.parentesis == "("):
          profundidad_parentesis = profundidad_parentesis + 1
          
        else:
          profundidad_parentesis = profundidad_parentesis - 1

        es_invalido_anterior = ant_cualquier_operando if valor_actual.parentesis == "(" else ant_cualquier_operador
        
        valor = comprovar_parentesis(True, valor_actual, valor_anterior, ant_parentesis, i, length, es_invalido_anterior)

        if (valor == 0):
          
          return 0

    return 1


          



          


class expresion(Check): # clase que usamos para definir cuándo estamos trabajando con múltiples proposiciones y operaciones

  __slots__ = ("array",)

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
