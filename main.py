from Logica.modelos import Logica, Proposicion, Operador
from Logica.validaciones import expresion

from Conjuntos.modelos import Conjunto_General, Conjunto

from check_parentesis import Parentesis
# pruebas
logica = Logica()

p = Proposicion(0)
parentesis1 = Parentesis("(")
parentesis2 = Parentesis(")")
no = Operador("¬")

# conjunto_general = Conjunto_General()

# conjunto = Conjunto("x", [1,1,2,3])

mi_expresion = expresion([parentesis1, no, p, parentesis2])

# Llamamos al método sobre el objeto, no sobre la clase
print(mi_expresion.evaluar())
