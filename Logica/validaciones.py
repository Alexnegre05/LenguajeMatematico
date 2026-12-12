

from Logica.operaciones import  Proposicion, Operador, Operacion
from mi_ast import AST # importamos el AST
from Logica.modelos import Logica

from Logica.simplificaciones import SimplificadorArbol


from check_parentesis import Parentesis, limpiar_parentesis, comprovar_parentesis

from Logica.operaciones import Proposicion, Operador, Operacion

class Check(Logica):

  __slots__ = ("array",)

  def check(self): # función que comprueba si el array es correcto; devolverá 0 si no lo es y 1 si está todo correcto

    
    limpiar_parentesis(self.array)
    
    length = len(self.array)

    if (length == 0): # Una expresión vacía tras limpiarla no es válida
      
      return 0

    i = 0 # (número que guarda la posición del array)

    # bucle que recorre cada posición del array

    # OPTIMIZACIÓN: Cambiamos el 'while (i < length)' manual por un 'for' con 'enumerate'
    # Esto elimina el coste de buscar por índice (valor_actual = self.array[i]) y el incremento manual (i = i + 1)
    for i, valor_actual in enumerate(self.array):

      

      isinstance_actual_proposicion = isinstance(valor_actual, Proposicion)
      
      isinstance_actual_operacion = isinstance(valor_actual, Operador)
      
      isinstance_actual_parentesis = isinstance(valor_actual, Parentesis)


      # aquí comprobamos que el usuario haya puesto un operador, una proposición o un delimitador
      if (isinstance_actual_proposicion == False and isinstance_actual_operacion == False and isinstance_actual_parentesis == False):
        
        raise Exception("La expresion contiene elementos que no son ni parentesis ni proposiciones ni operadores")


      
      # Creamos variables para ahorarr memoria solo si i > 0 para evitar búsquedas repetidas e innecesarias
      if (i > 0):

        valor_anterior = self.array[i - 1]
        
        ant_proposicion = isinstance(valor_anterior, Proposicion)
        
        ant_operacion = isinstance(valor_anterior, Operador)
        
        ant_parentesis = isinstance(valor_anterior, Parentesis)
      
      else:
        ant_proposicion = ant_operacion = ant_parentesis = False


      

      # 1. Validación de proposiciones
      if (isinstance_actual_proposicion == True):
        
        # Evita proposición seguida de proposición (ej: p q) o proposición tras paréntesis de cierre (ej: ) q)
        
        if (ant_proposicion == True or (ant_parentesis == True and valor_anterior.parentesis == ")")):
          return 0

      # 2. Validación de operadores

      
      
      elif (isinstance_actual_operacion == True):
        
        # Si es un negador "¬"

        if (i == length - 1): # evitamos el caso P v ¬ 
          return 0
        
        if (valor_actual.operador == "¬"):
          
          # Evita proposición seguida de negador directamente (ej: p ¬ q)
          
          if (ant_proposicion == True):
            return 0
        
        # Si es un operador binario (^, v, →...)
        
        else:
          # No puede ser el primer elemento (ej: ^ p) ni estar tras un operador binario (ej: p ^ v q) ni tras un "(" (ej: ( ^ p)
          if (i == 0 or (ant_operacion == True and valor_anterior.operador != "¬") or (ant_parentesis == True and valor_anterior.parentesis == "(")):
            
            return 0
          
          # No puede ser el último elemento (ej: p ^)
          if (i == length - 1):
            return 0

        

        

      # 3. Validación de parentesis
      elif (isinstance_actual_parentesis == True):
        
        # 1. Evitamos error si i == 0 (valor_anterior no existe aún)

        val_ant = valor_anterior if i > 0 else None
        
        # 2. Elegimos qué variable pasar como 'anterior' según el tipo de paréntesis

        es_invalido_anterior = ant_proposicion if valor_actual.parentesis == "(" else ant_operacion
        
        # 3. Llamamos manteniendo exactamente tu orden de argumentos y pasando los objetos enteros

        valor = comprovar_parentesis(isinstance_actual_parentesis, valor_actual, val_ant, ant_parentesis, i, length, es_invalido_anterior)
        
       

        if (valor == 0):
          return 0

    # FIN DEL BUCLE
    # al final del bucle, si hemos llegado hasta aquí significa que todo está bien, por lo que enviamos un 1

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

  def evaluar_nodo(self,node):

    if (node is None): # si es nulo devolvemos nulo
      return None

    # creamos estas variables para que no se tenga que estar llamando todo el rato
    derecha = node.nodo_derecha

    izquierda = node.nodo_izquierda
    
    central = node.nodo_central

    # este if es para el caso en el que tenemos el final de una rama del árbol

    if ( derecha is None and izquierda is None):

      return central

    # si es un operador evaluamos la izquierda y la derecha en la función

    right = self.evaluar_nodo(derecha)
    
    left = self.evaluar_nodo(izquierda)

    # ahora que sabemos que tenemos un operador calculamos la operación, tenemos que separar el caso de ¬ de los demás
    if (central.operador == "¬"):

      operation = Operacion(right, central, None)
      
      # Si hay un operador atrapado en la rama izquierda debido al slicing, lo ejecutamos sobre el resultado
      if (left != None and hasattr(left, 'operador') == True and left.operador == "¬"):
        
        result_intermedio = operation.Resultado()
        
        p_intermedia = Proposicion(result_intermedio)
        
        operation = Operacion(p_intermedia, left, None)
    else:

      operation = Operacion(left, central, right)

    result = operation.Resultado()

    # tenemos que poner el resultado dentro de una nueva proposición
    
    return Proposicion(result) # devolvemos la proposicion










  def evaluar(self): # función que evalúa la expresión después de haber comprobado que la sintaxis es correcta

    value = self.check()

    if (value == 0):
      raise Exception("Se ha introducido una expresion erronea")
    
    else:

      ast = AST(None)
      tree = ast.crear_ast(self.array, "operador", "parentesis")

      # comenzaremos evaluando solo la ¬ porque tiene más precedencia que las otras expresiones

      simplificator = SimplificadorArbol()
      
      tree = simplificator.simplificar_general(tree)

      result = self.evaluar_nodo(tree)

      return result.value # devolvemos el resultado
