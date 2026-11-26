# N3 · Logaritmo discreto acotado. Buscar: B multiplicaciones (exponencial en log B).
# Verificar: pow(g, x, p) por cuadrados repetidos, O(log B · (log p)²): polinómico.
def buscar(p, g, h, B):
    valor = 1
    for x in range(B + 1):
        if valor == h % p:
            return x
        valor = (valor * g) % p
    return None

def verificar(p, g, h, B, x):
    return 0 <= x <= B and pow(g, x, p) == h % p

x = buscar(23, 5, 8, 10)
assert x == 6 and verificar(23, 5, 8, 10, x)
assert buscar(23, 5, 8, 5) is None          # límite: x = 6 queda fuera de B
assert not verificar(23, 5, 8, 10, 11)      # certificado fuera de rango
print('x =', x, verificar(23, 5, 8, 10, x)) # x = 6 True
