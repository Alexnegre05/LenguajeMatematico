from Logica.modelos import Logica, Proposicion, Operador as OperadorLogico
from Logica.validaciones import expresion as expresion_logica

from Conjuntos.modelos import Conjunto_General, Conjunto, Comparadores, Operador, Pertenencia, Elemento
from Conjuntos.operaciones import OperacionSubconjunto, OperacionConjunto, OperacionPertenencia

from Conjuntos.validaciones import expresion

from check_parentesis import Parentesis

A = Conjunto("A", [1, 1, 2, 3])
B = Conjunto("B", [3, 4, 5, 5])
C = Conjunto("C", [1, 2])
vacio = Conjunto("∅", [])


# Fallo 1: Pertenencia dentro de paréntesis unida a un conjunto -> peta en OperacionConjunto
array_fallo_1 = [Parentesis("("), Elemento(2), Pertenencia("∈"), A, Parentesis(")"), Operador("∪"), B]

# Fallo 2: Elemento justo después de cerrar paréntesis -> pasa check() y peta en AST
array_fallo_2 = [Parentesis("("), A, Operador("∪"), B, Parentesis(")"), Elemento(3)]

# Fallo 3: Pertenencia dentro de paréntesis comparada con un conjunto -> peta en OperacionSubconjunto
array_fallo_3 = [Parentesis("("), Elemento(2), Pertenencia("∈"), A, Parentesis(")"), Comparadores("⊆"), B]

print(expresion(array_fallo_1).evaluar())
