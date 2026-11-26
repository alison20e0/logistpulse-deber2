# C1 · 3-SAT con DPLL (propagación unitaria + ramificación). Peor caso O(2^n·m). Verificador O(m).
# Variables: 1 R1M, 2 R2M (refrigerados en la mañana), 3 S1M (seco en la mañana), 4 AND (andén frío mañana), 5 EXT (turno extra)
def verificar(clausulas, a):
    return all(any(a.get(abs(l)) == (l > 0) for l in c) for c in clausulas)

def simplificar(cls, lit):
    out = []
    for c in cls:
        if lit in c:
            continue
        r = [l for l in c if l != -lit]
        if not r:
            return None          # conflicto
        out.append(r)
    return out

def dpll(cls, a=None):
    a = dict(a or {})
    while True:                  # propagación unitaria
        unit = next((c[0] for c in cls if len(c) == 1), None)
        if unit is None:
            break
        a[abs(unit)] = unit > 0
        cls = simplificar(cls, unit)
        if cls is None:
            return None
    if not cls:
        return a
    v = abs(cls[0][0])
    for lit in (v, -v):          # ramificación: cada rama fija una variable -> termina
        sub = simplificar(cls, lit)
        if sub is not None:
            r = dpll(sub, {**a, v: lit > 0})
            if r is not None:
                return r
    return None

reglas = [[1,2,3], [-1,-2], [-1,4], [-2,4], [1,2,-4], [3,5,-1], [-3,-4,5], [-5,1,2]]
sol = dpll(reglas)
sol = {v: sol.get(v, False) for v in range(1, 6)}
assert verificar(reglas, sol)
assert dpll(reglas + [[-1], [-2], [-3]]) is None     # variante insatisfacible
assert not verificar(reglas, {v: False for v in range(1, 6)})
print('asignación:', sol)
