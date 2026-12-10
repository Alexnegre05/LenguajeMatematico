

class Parentesis(): # clase que define los () 

  __slots__ = ("parentesis",) 

  def __init__(self, parentesis):
    
    if (parentesis == "(" or parentesis == ")"):
      self.parentesis = parentesis
    
    else:
      raise Exception("Parentesis mal puestos")

    
def check_parentesis(array):

        balance_parentesis = 0
       
        for elemento in array:
          
          if (isinstance(elemento, Parentesis) == True):  # comprobamos si el elemento es un delimitador
    
            if (elemento.parentesis == "("):
              
              balance_parentesis = balance_parentesis + 1
            else:
             
              balance_parentesis = balance_parentesis - 1

            if (balance_parentesis < 0): 
            
              raise Exception("los parentesis izquierda y derecha no son iguales")

        # comprobamos que los delimitadores tengan el mismo número de ( que de ) al final de el for

        if (balance_parentesis != 0): 

          raise Exception("los parentesis izquierda y derecha no son iguales")

    








# aquí tenemos una función que elimina solo los delimitadores primeros y últimos si empezamos con un delimitador y terminamos con otro diferente
# ejemplo de (p^q) a solo p^q, también tenemos que tener cuidado con casos como (p^q)^(pvq) porque aquí no podemos eliminar los delimitadores
def eliminar_parentesis_exteriores(array):

    if (len(array) < 2): # por si peta de que se ha añadido menos de 2 elementos

        return 0

    primero = array[0]
    ultimo = array[-1] # con esto el codigo es mas rapido, aqui no ponemos los isinstance en variables ya que solo aparecen una vez

    # aquí comprobamos si tenemos un último ) y un primer (, si no, devolvemos 0
    if (len(array) < 2 or isinstance(primero, Parentesis) == False or primero.parentesis != "(" or isinstance(ultimo, Parentesis) == False or ultimo.parentesis != ")"):
      return 0
    
    contador_parentesis = 1

    # dado que la primera y la ultima linea de el array ya sabemos que hay ( y hay ) 
    # el for puede empezar una posicion despues y finalizar una posicion antes
    # por eso si o si count delimeters ya empieza en 1

    # Optimizamos usando slicing [1:-1] para ignorar el primero y el último.
    # Iteramos directamente sobre los objetos en lugar de usar índices.

    # el for elem in lista es mas rapido
    for elemento in array[1:-1]:

      if (isinstance(elemento,Parentesis) == True):

        if (elemento.parentesis == "("): # sumamos uno cuando encontramos ( y restamos uno para )
          contador_parentesis = contador_parentesis + 1

        else:
          contador_parentesis = contador_parentesis - 1

      # Si el contador llega a 0 ANTES del final, significa que los paréntesis no son exteriores
      # Ejemplo: (p ^ q) ^ (r v s) -> Rompe aquí en el primer ')' because no envuelve todo
       
      if contador_parentesis == 0:

        return 0

    if contador_parentesis == 1: # si ha encontrado parentesis
      return 1


    return 0 # devolvemos 0 si los delimitadores no están en los extremos





def eliminar_parentesis_redundantes(array): # devolveremos 1 solo si hemos encontrado un delimitador doble
    
    # vamos hacia atrás
    
    if len(array) < 4: # si es menor a 4 no puede pasar que tengamos [(,(,),)]
        return 0
    
    valor_iteracion = -1
    
   


    for i in range(len(array)- 2,-1,-1): # vamos hasta -1 para el caso del 0
          

      # hemos encontrado un delimitador doble que es )) 
      if(isinstance(array[i], Parentesis) == True and array[i].parentesis == ")"):
        
        if(isinstance(array[i + 1], Parentesis) == True and array[i+1].parentesis == ")"):

          valor_iteracion = i
          break


    # otro for pero comprobamos si hemos encontrado otros delimitadores,
    # el if inicial es para evitar tener que hacer el for en caso de que no hayamos encontrado ))

    if (valor_iteracion != -1):

      numero_de_parentesis = 0 # usamos esto para comprobar si el número es correcto y saber si tenemos o no que eliminar los delimitadores
      # casos como ((p^q)) v (( r v s)) 
      
      for i in range(valor_iteracion,-1,-1):

          elemento_actual = array[i]

          es_parentesis = isinstance(elemento_actual, Parentesis)

          if (es_parentesis == True and elemento_actual.parentesis == ")"):
           
            numero_de_parentesis = numero_de_parentesis + 1
         
          elif (es_parentesis == True and elemento_actual.parentesis == "("):
            
            numero_de_parentesis = numero_de_parentesis -1  # restamos en este caso


          # aquí comprobamos que todo esté bien
          # la misma comprobación pero para (, ya que sabemos por el elif que el último elemento es un ( solo tenemos que comprobar el anterior para el ((
          # el i >0 es para i -1

          if (numero_de_parentesis == 0 and i > 0):

            elemento_anterior = array[i - 1]

            if(isinstance(elemento_anterior, Parentesis) == True and i != valor_iteracion and elemento_anterior.parentesis == "("): 
              
              # estamos comprobando que la i va hacia atrás, por lo que en lugar de i+1 es i - 1
              
               # guardamos los indices que queremos borrar
              der = valor_iteracion + 1

              izq = i - 1

              # esto es sumamos todos los elementos que estan antes de el primer parentesis izq a eliminar, lo mismo con el derecho,+ todo lo que hay en el medio
              # el :final el final ya es posicion -1 pero el inicio: no lo es, por eso hay que sumar + 1 en el del medio ya que no queremso empezar en el 
              # parentesis, lo mismo en el de der+1.

              array[:] = array[:izq] + array[izq+1:der] + array[der+1:] 

              # array[:] es que coge el array de resultado lo modifica respecto a el original y lo devuelve

              return 1

    return 0


def limpiar_parentesis(array):

    check_parentesis(array) # comprobamos que todo lo relacionado con los delimitadores esté bien

    value = 1

    
    while (value == 1): # este código es para eliminar los delimitadores exteriores ( expresión )
    
    # el bucle es para el caso de más de un delimitador como (( expresión ))

      value = eliminar_parentesis_exteriores(array) # eliminamos si podemos los delimitadores exteriores, si recibimos un 1

      if (value == 1):
        array[:] = array[1:-1] # restamos el primer y el último elemento, es mas rapido slicing que pop
        

    

    value2 = 1

    while(value2 == 1):
      
      value2 = eliminar_parentesis_redundantes(array)


def comprovar_parentesis(isinstance_actual_parentesis, valor_actual_parentesis, valor_anterior_parentesis, ant_parentesis, i, length, anterior):
   
      # 3. Validación de parentesis
      
      if (isinstance_actual_parentesis == True):
        
        # Si es paréntesis de apertura "("
        
        if (valor_actual_parentesis.parentesis == "("):
          
          # Evita "(" tras una proposición (ej: p ( ) o tras un ")" (ej: ) ( ), o conjunto...
          
          if (anterior == True or (ant_parentesis == True and valor_anterior_parentesis.parentesis == ")")):
            
            return 0
          
          # Evita que sea el último elemento (ej: p ^ ()
          
          if (i == length - 1):
            return 0
            
        # Si es paréntesis de cierre ")"
        else:
          
          # Evita que sea el primer elemento (ej: ) p) o que vaya tras un "(" vacío (ej: ()) o tras un operador binario (ej: p ^ ))
          
          if (i == 0 or (ant_parentesis == True and valor_anterior_parentesis.parentesis == "(") or anterior == True):
            
            return 0

      return 1 # si todo es correcto
