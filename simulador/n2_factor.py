# N2 · Factor acotado. Buscar: O(B·L²) (exponencial en L = bits). Verificar: O(L²).
def buscar_divisor(N, B):
    for d in range(2, min(B, N - 1) + 1):
        if N % d == 0:
            return d
    return None

def verificar_divisor(N, B, d):
    return 2 <= d <= B and N % d == 0

N, B = 91, 10
d = buscar_divisor(N, B)
assert d == 7 and verificar_divisor(N, B, d)
assert not verificar_divisor(91, 10, 13)   # divide, pero fuera del intervalo
assert buscar_divisor(97, 10) is None      # primo: respuesta "No"
assert buscar_divisor(4, 2) == 2           # límite d = B
print(d, verificar_divisor(N, B, d))       # 7 True
