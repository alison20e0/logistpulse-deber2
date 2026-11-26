# 4. Fase D · Fichas de los diez correos del simulador

**Modelo de cómputo supuesto (vale para todas las fichas):** máquina de Turing determinista o, de forma equivalente, una RAM con costo logarítmico. El **tamaño de la entrada** se mide en bits. En los grafos, una codificación razonable de V vértices y E aristas tiene tamaño polinómico en V + E. En los casos numéricos (N2, N3), los números llegan **en binario**, de modo que un entero N mide L ≈ log₂ N bits. Las tres etiquetas se usan como **niveles de evidencia** (sección 2 del enunciado): P ⊆ NP y NP-completo ⊆ NP.

Variables: V = vértices, E = aristas, n = vértices o centros, m = cláusulas, L = bits, B = cota numérica, k = presupuesto de la cobertura, M(L) = costo de multiplicar o dividir números de L bits (O(L²) con el método escolar).

---

## Tabla resumen

| ID | Problema (versión analizada) | Clasificación y evidencia | ¿Decidible? | Algoritmo | Exacto / aprox. | Tiempo (peor caso) | Espacio | Resultado de la instancia |
|---|---|---|---|---|---|---|---|---|
| P1 | Alcanzabilidad s→t (decisión) | **P**: algoritmo polinómico | Sí | BFS | Exacto | O(V+E) | O(V) | **Sí**: Durán→Quito→Norte |
| P2 | Camino mínimo con pesos ≥ 0 (optimización; decisión: ¿costo ≤ K?) | **P** | Sí | Dijkstra | Exacto | O((V+E) log V) | O(V+E) | 8 h, dos rutas empatadas |
| P3 | Flujo máximo (optimización; decisión: ¿flujo ≥ K?) | **P** | Sí | Edmonds–Karp | Exacto | O(V·E²) | O(V+E) | **10 camiones/día** |
| N1 | Isomorfismo de grafos | **NP**: certificado = biyección | Sí | Búsqueda exhaustiva de permutaciones | Exacto | O(n!·n²) | O(n²) | **Sí**, p = [1,0,2] |
| N2 | ¿N tiene divisor d, 2 ≤ d ≤ B? | **NP**: certificado = d | Sí | Prueba por división exhaustiva | Exacto | O(B·M(L)), exponencial en L | O(L) | **Sí**, d = 7 |
| N3 | Log. discreto acotado: ¿∃x ≤ B, gˣ ≡ h (mod p)? | **NP**: certificado = x | Sí | Búsqueda exhaustiva con exponenciación modular | Exacto | O(B·M(log p)), exponencial en log B | O(log p) | **Sí**, x = 6 |
| N4 | Automorfismo no trivial | **NP**: certificado = permutación ≠ id | Sí | Permutaciones + verificación de adyacencia | Exacto | O(n!·n²) | O(n²) | **Sí**, p = [0,2,1] |
| C1 | 3-SAT (asignación de vehículos a franjas) | **NP-completo**: Cook–Levin + SAT ≤p 3-SAT | Sí | DPLL / retroceso con poda | Exacto | O(2ⁿ·m) | O(n·m) | **Satisfacible** |
| C2 | TSP de decisión: ¿recorrido ≤ L? | **NP-completo**: HAM-CYCLE ≤p TSP | Sí | Backtracking / permutaciones (+ Held–Karp; heurística NN) | Exacto (NN: heurística) | O(n!·n); Held–Karp O(n²2ⁿ) | O(n); HK O(n2ⁿ) | **Sí**, 15 km ≤ 20 |
| C3 | Vertex Cover: ¿cobertura ≤ k? | **NP-completo**: 3-SAT ≤p VC (Karp); IS ≤p VC | Sí | Backtracking / subconjuntos (+ 2-aproximación) | Exacto (aprox. ≤ 2·OPT) | O(2ⁿ·E) | O(n) | **Sí**, {B} con k = 1 |

Respuestas que hay que marcar en el simulador para cada correo: ver `docs/06_respuestas_simulador.md`.

---

## P1 · ¿Puede llegar el envío a la zona Norte? (Daniela Paredes, Planificación)

**Resumen:** el cliente Norte recibe entre 10:00 y 12:00. Hay que confirmar si existe una secuencia de tramos habilitados desde Planta Durán hasta Norte, considerando que un cierre de vías pudo dejar fuera una conexión.

- **Entrada:** grafo dirigido G = (V, E) con los tramos activos, origen s = Durán y destino t = Norte. **Salida:** Sí/No (y el camino como evidencia). **Versión:** decisión, ALCANZABILIDAD(G, s, t).
- **Clasificación: P.** **Evidencia:** BFS decide el problema en tiempo lineal en el tamaño del grafo.
- **Decidibilidad y computabilidad:** **decidible**. BFS marca cada vértice visitado una sola vez, así que hace como máximo V extracciones de la cola y revisa cada arista una vez, y luego se detiene. Responde Sí al encontrar t y No al vaciarse la cola. La función que se computa es la relación de alcanzabilidad.
- **Algoritmo:** BFS, **exacto**. Elegimos BFS porque los tramos no tienen pesos (solo importa si existen). DFS también es correcto y tiene la misma complejidad; BFS además devuelve el camino con menos tramos.
- **Big-O:** tiempo **O(V + E)**, espacio **O(V)** (cola, visitados, padres) con lista de adyacencia.
- **Código:** `logistpulse/casos/grupo_p.py::alcanzable`. **Pruebas:** `test_p1_*` (alcanzable, no alcanzable, sentido de las aristas, origen = destino, nodo inexistente, arista inválida).
- **Salida observada:** Durán→Norte = `['Durán', 'Quito', 'Norte']` (**Sí**). Quito→Sur = `None` (**No**). Con el tramo Quito–Norte cerrado, Durán→Norte = `None` (**No**).
- **Respuesta al correo:** **Sí** hay acceso por Durán → Quito → Norte (2 tramos). Si el cierre de anoche afectó a Quito–Norte, **no habría ruta**, porque Guayaquil solo conecta con Sur. Conviene confirmar ese tramo antes de despachar el camión.

## P2 · Ruta mínima entre centros de distribución (Marco Cedeño, Transporte)

**Resumen:** hay que obtener el tiempo mínimo CD Quito → CD Guayaquil con tiempos no negativos, la ruta sugerida y qué debe guardar el sistema para reconstruirla.

- **Entrada:** grafo dirigido ponderado, con w(e) ≥ 0 en horas, y el origen Quito. **Salida:** dist[v] para todo v, y la ruta y el costo hasta Guayaquil. **Versión:** optimización. La decisión asociada es "¿existe una ruta con costo ≤ K?", que también está en P.
- **Clasificación: P.** **Evidencia:** Dijkstra resuelve el problema en tiempo polinómico.
- **Decidibilidad y computabilidad:** **decidible** (o computable, como función de optimización). Cada vértice se cierra una sola vez y cada arista se relaja un número finito de veces.
- **Algoritmo:** Dijkstra con heap, **exacto**. Para reconstruir la ruta, el sistema **debe guardar pred[v]** (el predecesor en la ruta óptima). **No sirve con pesos negativos:** al cerrar un vértice se supone que su distancia ya no puede bajar, y una arista negativa posterior podría bajarla. En ese caso se usa Bellman–Ford, O(VE), que también detecta ciclos negativos. Floyd–Warshall, O(V³), no se justifica para un solo origen.
- **Big-O:** tiempo **O((V + E) log V)**, espacio **O(V + E)**.
- **Código:** `grupo_p.py::ruta_menor_tiempo`, que usa `logistpulse/grafo.py::dijkstra`. **Pruebas:** `test_p2_*` (empate, peso negativo rechazado) y `tests/test_grafo.py`.
- **Salida observada:** tiempo mínimo **8 h**, con **dos rutas óptimas**: Quito→Ambato→Guayaquil (5+3) y Quito→Latacunga→Guayaquil (2+6).
- **Respuesta al correo:** las dos rutas cuestan 8 h. Se puede elegir cualquiera; el desempate se decide con un criterio operativo (por ejemplo, el estado de la vía o el combustible). El sistema debe conservar dist[] y pred[] (y, si se quieren todas las rutas empatadas, la lista de predecesores de cada nodo).

## P3 · Máximo de camiones hacia clientes (Luis Vaca, Distribución)

**Resumen:** cuántos camiones por día pueden llegar de Planta a Clientes sin exceder la capacidad de ningún tramo. Se pide un registro reproducible de las actualizaciones y una advertencia: la suma de capacidades de salida no equivale al flujo real.

- **Entrada:** red dirigida con capacidades enteras c(e) ≥ 0, fuente s = Planta y sumidero t = Clientes. **Salida:** el valor del flujo máximo y el flujo por tramo. **Versión:** optimización. La decisión "¿flujo ≥ K?" está en P.
- **Clasificación: P.** **Evidencia:** Edmonds–Karp corre en O(V·E²), una cota que no depende de los valores de las capacidades.
- **Decidibilidad y computabilidad:** **decidible**. Cada aumento sube el flujo en al menos 1 (capacidades enteras) y Edmonds–Karp hace O(V·E) aumentos, porque las distancias en el grafo residual no decrecen.
- **Algoritmo:** Edmonds–Karp (Ford–Fulkerson con caminos aumentantes buscados por BFS), **exacto**. Ford–Fulkerson con DFS arbitrario también termina con capacidades enteras, pero su cota depende del valor del flujo máximo: O(E·|f*|), que es pseudo-polinomial.
- **Big-O:** tiempo **O(V·E²)**, espacio **O(V + E)** para el grafo residual.
- **Código:** `grupo_p.py::edmonds_karp`, que devuelve el valor, el flujo por arista, el **registro de aumentos** y el **corte mínimo**. **Pruebas:** `test_p3_*` (capacidades, conservación del flujo, flujo = corte, capacidad inválida).
- **Salida observada (registro):** (1) Planta→Guayaquil→Clientes +5, acumulado 5. (2) Planta→Quito→Clientes +4, acumulado 9. (3) Planta→Quito→Guayaquil→Clientes +1, acumulado **10**. Corte mínimo {Quito→Clientes (4), Guayaquil→Clientes (6)} = 10, lo que **certifica** que 10 es el máximo (teorema flujo-máximo/corte-mínimo).
- **Respuesta al correo:** **10 camiones/día**. Aunque desde la planta salen 7 + 5 = 12 de capacidad, los tramos de entrada a Clientes (4 + 6) limitan el flujo a 10.

## N1 · Comparar topologías equivalentes (Elena Ruiz, Arquitectura)

**Resumen:** antes de migrar, hay que decidir si dos redes tienen la misma estructura de conexiones, es decir, si existe una biyección entre nodos que preserve las aristas, y entregar esa biyección como evidencia.

- **Entrada:** dos grafos no dirigidos A y B (matrices de adyacencia n×n). **Salida:** Sí/No y, si la respuesta es Sí, la biyección. **Versión:** decisión, ISOMORFISMO DE GRAFOS (GI).
- **Clasificación: NP.** **Certificado:** una permutación p de {0..n−1}, de tamaño O(n log n) bits. **Verificador:** comprobar que p es una biyección y que A[i][j] = B[p(i)][p(j)] para todo i, j, lo que cuesta **O(n²)**. Como ese verificador corre en tiempo polinómico en el tamaño de la entrada (n²), GI ∈ NP. **Esto no demuestra** que GI sea NP-completo ni que esté fuera de P. De hecho, no se conoce una reducción desde un problema NP-completo; el mejor algoritmo conocido es cuasi-polinómico (Babai, 2015) y GI se considera candidato a "NP-intermedio".
- **Decidibilidad y computabilidad:** **decidible**. Hay n! biyecciones (un número finito), se enumeran y se verifica cada una.
- **Algoritmo:** búsqueda exhaustiva de permutaciones, **exacta**, con poda por secuencia de grados (si los grados no coinciden, se responde No de inmediato). Es aceptable para el tamaño del expediente, pero no para redes grandes. En la práctica se usan herramientas especializadas como *nauty* o *VF2*.
- **Big-O:** búsqueda **O(n!·n²)** en el peor caso; verificación **O(n²)**; espacio **O(n²)**.
- **Código:** `grupo_np.py::buscar_isomorfismo` y `verificar_isomorfismo`. **Pruebas:** `test_n1_*` (Sí, certificado falso rechazado, No por distinto número de aristas, matriz inválida).
- **Salida observada:** **Sí**, con p = [1, 0, 2]: el nodo central 1 de A corresponde al nodo 0 de B; verificado = True.
- **Respuesta al correo:** las topologías **son isomorfas**. La evidencia es el mapeo A1↔B0, A0↔B1, A2↔B2, que el verificador comprueba en O(n²). La migración puede aprobarse.

## N2 · ¿Tiene N un factor en este intervalo? (Andrés Molina, Seguridad)

**Resumen:** dado un identificador N y un límite B (en binario), hay que decidir si existe un divisor d con 2 ≤ d ≤ B, separando la rutina que busca de la que valida.

- **Entrada:** enteros N ≥ 2 y B, de tamaño **L = ⌈log₂N⌉ + ⌈log₂B⌉ bits**. **Salida:** Sí/No (y d). **Versión:** decisión.
- **Clasificación: NP.** **Certificado:** d, con a lo sumo L bits. **Verificador:** 2 ≤ d ≤ B y N mod d = 0, una sola división, **O(M(L)) = O(L²)**: polinómico. Por lo tanto, el problema ∈ NP. Además está en **coNP** (la factorización prima completa, verificable con AKS en tiempo polinómico, certifica el "No"), por lo que **no se espera que sea NP-completo** (si lo fuera, NP = coNP). Tampoco se conoce que esté en P.
- **Decidibilidad y computabilidad:** **decidible**. Hay a lo sumo B − 1 candidatos, una cantidad finita.
- **Algoritmo:** prueba por división exhaustiva, **exacta**. Una criba o los algoritmos de factorización avanzados (Pollard ρ, GNFS) mejoran el caso práctico, pero no son polinómicos en L.
- **Big-O:** búsqueda **O(B·M(L)) = O(B·L²)**. Como B puede valer hasta ~2^{L/2}, es **exponencial en el tamaño de la entrada**, aunque sea "lineal en B" (pseudo-polinomial). Verificación **O(L²)**. Espacio **O(L)**.
- **Código:** `grupo_np.py::buscar_factor` y `verificar_factor`. **Pruebas:** `test_n2_factor` (Sí, divisor fuera del rango, primo, límite d = B, N inválido).
- **Salida observada:** N = 91, B = 10 → **d = 7**, verificado True (91 = 7·13). Con N = 97 (primo) → None.
- **Respuesta al correo:** **Sí**, d = 7. Encontrar d cuesta hasta B divisiones, que es exponencial en la longitud binaria de B. Verificar d cuesta una sola división: polinómico.

## N3 · ¿Existe exponente x que produzca h? (Paola León, Seguridad TI)

**Resumen:** con p primo, g, h y B, hay que decidir si existe x ∈ [0, B] tal que gˣ ≡ h (mod p), separando búsqueda y verificador.

- **Entrada:** p, g, h y B en binario. Tamaño L = O(log p + log B). **Salida:** Sí/No (y x). **Versión:** decisión, LOGARITMO DISCRETO ACOTADO.
- **Clasificación: NP.** **Certificado:** x (≤ log B bits). **Verificador:** 0 ≤ x ≤ B y pow(g, x, p) = h, usando exponenciación por cuadrados repetidos: O(log x) multiplicaciones modulares, es decir **O(log B · M(log p))**, polinómico en L. Esto prueba la pertenencia a NP, pero **no** que el problema sea NP-completo; tampoco se espera que lo sea, porque también está en coNP.
- **Decidibilidad y computabilidad:** **decidible**. Hay B + 1 candidatos, una cantidad finita.
- **Algoritmo:** búsqueda exhaustiva acumulando g^x mod p, **exacta**. *Baby-step giant-step* reduce el tiempo a O(√B) multiplicaciones, pero a cambio de O(√B) de memoria, y sigue siendo exponencial en log B.
- **Big-O:** búsqueda **O(B·M(log p))**, exponencial en el tamaño binario de B. Verificación **O(log B·M(log p))**. Espacio **O(log p)**.
- **Código:** `grupo_np.py::buscar_log_discreto` y `verificar_log_discreto`. **Pruebas:** `test_n3_log_discreto` (Sí, límite B = 5 que deja fuera x = 6, x = 0, certificado fuera del rango).
- **Salida observada:** p = 23, g = 5, h = 8, B = 10 → **x = 6** (5⁶ = 15625 ≡ 8 mod 23), verificado True.
- **Respuesta al correo:** **Sí**, x = 6. Solo se usaron los parámetros ficticios de la estación.

## N4 · ¿La topología tiene una simetría? (Santiago Jaramillo, Analítica)

**Resumen:** hay que decidir si el plano de la bodega tiene una reasignación de posiciones distinta de la identidad que mantenga las adyacencias, entregando la permutación como certificado. Si no la tiene, hay que explicar cómo se concluye.

- **Entrada:** un grafo no dirigido (matriz n×n). **Salida:** Sí/No (y la permutación). **Versión:** decisión, AUTOMORFISMO NO TRIVIAL (GA).
- **Clasificación: NP.** **Certificado:** una permutación p ≠ id. **Verificador:** comprobar que p es biyección, que p ≠ id y que A[i][j] = A[p(i)][p(j)], lo que cuesta **O(n²)**. Por lo tanto GA ∈ NP. GA se reduce polinómicamente a GI, y **no se sabe** que sea NP-completo.
- **Decidibilidad y computabilidad:** **decidible**. Se enumeran las n! − 1 permutaciones no identidad. Si ninguna pasa el verificador, se ha **agotado un espacio finito** y la respuesta es No.
- **Algoritmo:** permutaciones + verificación de adyacencia, **exacto**.
- **Big-O:** búsqueda **O(n!·n²)**; verificación **O(n²)**; espacio **O(n²)**.
- **Código:** `grupo_np.py::buscar_automorfismo` y `verificar_automorfismo`. **Pruebas:** `test_n4_automorfismo` (triángulo → Sí; grafo asimétrico de 6 vértices → No; la identidad se rechaza como certificado).
- **Salida observada:** triángulo → **p = [0, 2, 1]** (se intercambian las zonas 1 y 2), verificado True. El grafo asimétrico (aristas 0-1, 0-2, 0-3, 1-2, 1-4, 3-5) → None tras revisar las 719 permutaciones.
- **Respuesta al correo:** el plano **sí tiene simetría**: intercambiar las zonas 1 y 2 preserva todas las adyacencias, así que se pueden reutilizar las reglas de ubicación.

## C1 · ¿Hay una asignación que cumpla todas las reglas? (Mónica Ruiz, Planificación)

**Resumen:** hay que asignar vehículos a franjas de carga respetando incompatibilidades de capacidad, horario y mercancía, y compromisos simultáneos, expresados como variables y cláusulas booleanas. Se pide el horario candidato y un verificador.

- **Entrada:** una fórmula en CNF con a lo sumo 3 literales por cláusula, n variables y m cláusulas. Variables de la instancia: R1M, R2M (los refrigerados cargan en la mañana), S1M (el camión seco carga en la mañana), AND (el andén frío se usa en la mañana) y EXT (turno extra en la tarde). Hay 8 reglas, codificadas en `REGLAS_C1`, por ejemplo (¬R1M ∨ ¬R2M) "un solo andén frío". **Salida:** Sí/No y la asignación. **Versión:** decisión, 3-SAT.
- **Clasificación: NP-completo.**
  - *Pertenencia a NP:* el certificado es la asignación (n bits). `verificar_sat` revisa que cada cláusula tenga un literal verdadero, en **O(m·3)**.
  - *Dureza:* **Cook–Levin (1971)** demuestra que SAT es NP-completo: toda máquina NP con tiempo polinómico se codifica como una fórmula de tamaño polinómico. **SAT ≤p 3-SAT (Karp, 1972):** una cláusula (l₁ ∨ … ∨ l_k) con k > 3 se reemplaza por (l₁ ∨ l₂ ∨ y₁)(¬y₁ ∨ l₃ ∨ y₂)…(¬y_{k−3} ∨ l_{k−1} ∨ l_k), con variables nuevas y_i. La salida tiene tamaño O(Σ|c|) y la fórmula nueva es satisfacible ⇔ la original lo es. La reducción está implementada en `sat_a_3sat` y probada en `test_c1_reduccion_sat_a_3sat_preserva_satisfacibilidad`.
  - El problema del correo **es** 3-SAT: cualquier instancia de 3-SAT se interpreta como reglas de asignación (identidad), así que su versión general es NP-completa.
- **Decidibilidad y computabilidad:** **decidible**. Hay 2ⁿ asignaciones (finitas). DPLL termina porque cada rama fija al menos una variable y la profundidad es ≤ n.
- **Algoritmo:** **DPLL** (propagación unitaria + literal puro + ramificación), **exacto**. Se compara con la fuerza bruta en 200 fórmulas aleatorias con resultados coincidentes. Los solucionadores CDCL modernos resuelven instancias industriales enormes, pero su peor caso sigue siendo exponencial.
- **Big-O:** **O(2ⁿ·m)** en el peor caso (DPLL poda mucho en la práctica); espacio **O(n·m)** por las copias de cláusulas en la recursión. Verificación **O(m)**.
- **Código:** `grupo_npc.py::dpll`, `verificar_sat`, `sat_fuerza_bruta` y `sat_a_3sat`. **Pruebas:** `test_c1_*`.
- **Salida observada:** **Satisfacible**: R1M = V, R2M = F, S1M = F, AND = V, EXT = V (2 nodos de búsqueda), verificado True. En la variante que además exige ¬R1M, ¬R2M y ¬S1M (ningún camión en la mañana), el resultado es **insatisfacible**.
- **Respuesta al correo:** **sí existe** una asignación: R1 carga en la mañana con el andén frío, R2 y S1 cargan en la tarde y se habilita el turno extra. No hace falta renegociar la ventana. Con n decisiones el espacio de posibilidades es 2ⁿ: con 20 vehículos-franja ya son más de 10⁶, y con 60 son más de 10¹⁸.

## C2 · ¿Existe una ruta hamiltoniana dentro del presupuesto? (Jorge Tapia, Ruteo)

**Resumen:** hay que visitar todos los centros del manifiesto y volver al punto de salida con un presupuesto de L km, y decidir si existe al menos un recorrido que lo cumpla. Se debe distinguir esta pregunta de pedir el recorrido más barato.

- **Entrada:** una matriz de distancias n×n (no negativas) y L. **Salida:** Sí/No y un recorrido. **Versión: decisión** (TSP-DEC). La versión de optimización, "dame el recorrido mínimo", es NP-difícil y no es un problema de decisión. Si se tiene la de decisión, la de optimización se obtiene con búsqueda binaria sobre L.
- **Clasificación: NP-completo.**
  - *NP:* el certificado es el recorrido (permutación + retorno). `verificar_tsp` revisa que cada centro aparezca exactamente una vez, que se vuelva al inicio y que el costo sea ≤ L, en **O(n)**.
  - *Dureza:* **HAM-CYCLE ≤p TSP-DEC** (HAM-CYCLE es NP-completo según Karp, 1972). Dado G = (V, E), se construye el grafo completo con peso 1 si {u, v} ∈ E y 2 si no, y se fija L = n. G tiene un ciclo hamiltoniano ⇔ existe un recorrido de costo ≤ n, porque cualquier arista de peso 2 obliga a superar n. La construcción cuesta O(n²). Está implementada en `ciclo_hamiltoniano_a_tsp` y probada con C4 (Sí) y una estrella (No).
- **Decidibilidad y computabilidad:** **decidible**. Fijando el centro de salida quedan (n−1)! recorridos, una cantidad finita.
- **Algoritmo:** backtracking o enumeración de permutaciones para la decisión, **exacto**, que se detiene en el primer recorrido ≤ L. Para la optimización exacta se usa **Held–Karp**, O(n²·2ⁿ). La **heurística del vecino más cercano**, O(n²), no ofrece garantía: si encuentra un recorrido ≤ L, el "Sí" es válido (tiene certificado), pero si no lo encuentra, **no puede afirmar "No"**.
- **Big-O:** decisión exhaustiva **O(n!·n)** de tiempo y **O(n)** de espacio. Held–Karp **O(n²·2ⁿ)** de tiempo y **O(n·2ⁿ)** de espacio. Verificación **O(n)**.
- **Código:** `grupo_npc.py::tsp_decision`, `tsp_optimo`, `tsp_vecino_mas_cercano`, `verificar_tsp` y `ciclo_hamiltoniano_a_tsp`. **Pruebas:** `test_c2_*`.
- **Salida observada:** con L = 20 se obtiene Planta→Quito→Guayaquil→Planta = 4+3+8 = **15 km ≤ 20** → **Sí**, verificado. Casos límite: L = 15 → Sí y L = 14 → No. Instancia de 6 centros: el óptimo (Held–Karp y fuerza bruta) es 26 y el vecino más cercano da 33. Con L = 28 el método exacto responde Sí y la heurística no lo encuentra, lo que muestra que la heurística no decide el problema.
- **Respuesta al correo:** **sí** existe un recorrido dentro del presupuesto (15 km). Con 3 centros hay 2 recorridos distintos; con 10 hay 362 880 y con 20 hay ~1,2·10¹⁷. Por eso, para manifiestos grandes se recomiendan heurísticas o metaheurísticas con verificación del resultado, asumiendo que no garantizan el óptimo.

## C3 · ¿Bastan k equipos para cubrir los corredores? (Carla Núñez, Red logística)

**Resumen:** hay como máximo k equipos de inspección y cada corredor entre zonas debe tener un equipo en al menos uno de sus extremos. Hay que decidir si alcanza, entregar la selección como certificado y crear un verificador separado.

- **Entrada:** un grafo no dirigido G = (V, E) (zonas y corredores) y k. **Salida:** Sí/No y la selección S. **Versión:** decisión, VERTEX COVER.
- **Clasificación: NP-completo.**
  - *NP:* el certificado es S ⊆ V. `verificar_cobertura` comprueba que |S| ≤ k y que toda arista tenga un extremo en S, en **O(V + E)**.
  - *Dureza:* **3-SAT ≤p VERTEX COVER (Karp, 1972).** Por cada variable se crea una arista (x, ¬x) y por cada cláusula un triángulo cuyos vértices se unen al literal correspondiente; se toma k = n + 2m. La fórmula es satisfacible ⇔ existe una cobertura de tamaño k. Una reducción más directa: **INDEPENDENT-SET ≤p VC**, porque I es independiente ⇔ V∖I es una cobertura, de modo que (G, j) ↦ (G, |V| − j). Está implementada en `conjunto_independiente_a_vc`.
- **Nota de consistencia:** la ficha del portal del simulador describe que *"toda zona esté cubierta por un almacén propio o vecino"*, lo que corresponde a **Dominating Set**. El correo y el código describen *"cada corredor debe tener un equipo en al menos uno de sus extremos"*, que es **Vertex Cover**. Analizamos la versión del correo. La clasificación no cambia, porque Dominating Set también es NP-completo. En esta instancia ambos dan la misma respuesta: {B} domina a A, B y C.
- **Decidibilidad y computabilidad:** **decidible**. Hay a lo sumo Σ_{i≤k} C(V, i) ≤ 2^V subconjuntos.
- **Algoritmo:** backtracking o enumeración de subconjuntos de tamaño creciente, **exacto**. Como alternativa se usa la **2-aproximación** por emparejamiento maximal, O(V + E), que garantiza |S| ≤ 2·OPT pero no decide el problema exactamente. Si k es pequeño, existe el método FPT de ramificación O(2^k·E).
- **Big-O:** exacto **O(2^V·E)** en el peor caso de tiempo, **O(V)** de espacio. Verificación **O(V + E)**.
- **Código:** `grupo_npc.py::vertex_cover_exacto`, `vertex_cover_2aprox`, `verificar_cobertura` y `conjunto_independiente_a_vc`. **Pruebas:** `test_c3_*`.
- **Salida observada:** corredores A-B y B-C con k = 1 → **S = {B}**, verificado. Con k = 0 → No. Mapa de 7 zonas y 8 corredores: el óptimo exacto es 4 (con k = 3 la respuesta es No) y la 2-aproximación usa 6 ≤ 2·4.
- **Respuesta al correo:** **sí**, un solo equipo en la zona B cubre ambos corredores. El esfuerzo exacto crece como 2^V: con 40 zonas son ~10¹² subconjuntos.
