from Logica.modelos import Logica, Proposicion, Operador as OperadorLogico
from Logica.validaciones import expresion

from Conjuntos.modelos import Conjunto_General, Conjunto, Comparadores, Operador, Pertenencia
from Conjuntos.operaciones import OperacionSubconjunto, OperacionConjunto, OperacionPertenencia

from check_parentesis import Parentesis
# pruebas



# 1. Prueba de creación y limpieza de duplicados
A = Conjunto("A", [1, 1, 2, 3])
B = Conjunto("B", [3, 4, 5, 5])
C = Conjunto("C", [1, 2])
vacio = Conjunto("∅", [])

print("Conjunto A (sin duplicados):", A)  # Debe mostrar {1, 2, 3}
print("Conjunto B (sin duplicados):", B)  # Debe mostrar {3, 4, 5}

# 2. Pruebas de OperacionConjunto (devuelven un nuevo Conjunto)
union = OperacionConjunto(A, Operador("∪"), B).resultado()
print("A ∪ B:", union)  # Debe dar {1, 2, 3, 4, 5}

interseccion = OperacionConjunto(A, Operador("∩"), B).resultado()
print("A ∩ B:", interseccion)  # Debe dar {3}

diferencia = OperacionConjunto(A, Operador("-"), B).resultado()
print("A - B:", diferencia)  # Debe dar {1, 2}

dif_simetrica = OperacionConjunto(A, Operador("Δ"), B).resultado()
print("A Δ B:", dif_simetrica)  # Debe dar {1, 2, 4, 5}

# 3. Pruebas de OperacionSubconjunto (devuelven 1 o 0)
sub1 = OperacionSubconjunto(C, Comparadores("⊆"), A).resultado()
print("C ⊆ A (esperado 1):", sub1)

sub2 = OperacionSubconjunto(B, Comparadores("⊆"), A).resultado()
print("B ⊆ A (esperado 0):", sub2)

no_sub = OperacionSubconjunto(B, Comparadores("⊈"), A).resultado()
print("B ⊈ A (esperado 1):", no_sub)

sub_vacio = OperacionSubconjunto(vacio, Comparadores("⊆"), A).resultado()
print("∅ ⊆ A (esperado 1):", sub_vacio)

# 4. Pruebas de OperacionPertenencia (devuelven 1 o 0)
pert1 = OperacionPertenencia(2, Pertenencia("∈"), A).resultado()
print("2 ∈ A (esperado 1):", pert1)

pert2 = OperacionPertenencia(9, Pertenencia("∈"), A).resultado()
print("9 ∈ A (esperado 0):", pert2)

no_pert = OperacionPertenencia(9, Pertenencia("∉"), A).resultado()
print("9 ∉ A (esperado 1):", no_pert)