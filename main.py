

from Conjuntos.modelos import Conjunto_General, Conjunto, Comparadores, Operador, Pertenencia
from Conjuntos.operaciones import OperacionSubconjunto, OperacionConjunto, OperacionPertenencia, Elemento

from Conjuntos.validaciones import expresion

from check_parentesis import Parentesis
# pruebas



# Conjuntos de prueba
A = Conjunto("A", [1, 2, 3])
B = Conjunto("B", [3, 4, 5])
C = Conjunto("C", [1, 2])
vacio = Conjunto("∅", [])

# --- 1. PRUEBAS VÁLIDAS ---

# Caso 1: Operaciones combinadas con paréntesis -> ({1, 2, 3, 4, 5}) - {1, 2} = {3, 4, 5}
array_1 = [Parentesis("("), A, Operador("∪"), B, Parentesis(")"), Operador("-"), C]
print("1. (A ∪ B) - C ->", expresion(array_1).evaluar())

# Caso 2: Precedencia sin paréntesis (∩ va antes que ∪) -> A ∪ (B ∩ C) = {1, 2, 3} ∪ {} = {1, 2, 3}
array_2 = [A, Operador("∪"), B, Operador("∩"), C]
print("2. A ∪ B ∩ C ->", expresion(array_2).evaluar())

# Caso 3: Diferencia simétrica y subconjunto -> C ⊆ (A Δ B) -> {1, 2} ⊆ {1, 2, 4, 5} = 1
array_3 = [C, Comparadores("⊆"), Parentesis("("), A, Operador("Δ"), B, Parentesis(")")]
print("3. C ⊆ (A Δ B) ->", expresion(array_3).evaluar())

# Caso 4: Pertenencia con operación de conjuntos -> 4 ∈ (B - A) -> 4 ∈ {4, 5} = 1
array_4 = [Elemento(4), Pertenencia("∈"), Parentesis("("), B, Operador("-"), A, Parentesis(")")]
print("4. 4 ∈ (B - A) ->", expresion(array_4).evaluar())

# --- 2. PRUEBAS DE ERROR (Todas deben lanzar 'Se ha introducido una expresion erronea') ---

casos_invalidos = [
    ("Pertenencia dentro de paréntesis", [Parentesis("("), Elemento(2), Pertenencia("∈"), A, Parentesis(")"), Operador("∪"), B]),
    ("Elemento tras cierre de paréntesis", [Parentesis("("), A, Operador("∪"), B, Parentesis(")"), Elemento(3)]),
    ("Subconjunto dentro de paréntesis", [Parentesis("("), C, Comparadores("⊆"), A, Parentesis(")"), Operador("∩"), B]),
    ("Elemento en unión", [Elemento(3), Operador("∪"), A]),
    ("Dos operadores seguidos", [A, Operador("∪"), Operador("∩"), B]),
    ("Dos conjuntos seguidos", [A, B]),
]

print("\n--- Comprobando casos inválidos ---")
for nombre, arr in casos_invalidos:
    try:
        res = expresion(arr).evaluar()
        print(f"[FALLO] {nombre}: pasó cuando no debía -> {res}")
    except Exception as e:
        print(f"[OK] {nombre}: bloqueado correctamente -> {e}")