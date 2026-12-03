#Realizando operações de conjuntos em Python

A = {1, 2, 4, 6, 8}
B = {1, 2, 3, 4, 5}

print("União de Conjuntos")
print( A.union(B) )
print(A | B)

print("Interseção de Conjuntos")
print(A.intersection(B))
print(A & B)

print("Diferença de conjunto")
print(A.difference(B))
print(A - B)

print(B.difference(A))
print(B - A)

print("Diferença Simétrica de Conjunto")
print(A.symmetric_difference(B))