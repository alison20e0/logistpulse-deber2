# 6. Guía para responder los 10 correos en el simulador

En el formulario de cada correo, marquen lo siguiente. Los tres primeros campos tienen autocorrección; la clave del simulador se verificó contra su propio código. En **Decidibilidad**, los 10 correos son **Decidible**. Los textos de *Computabilidad* y *Complejidad* se pueden copiar de la ficha correspondiente (`docs/04_fichas_correos.md`) y el *Código* del archivo indicado.

| # | Correo | Clasificación | Algoritmo (opción exacta del desplegable) | Estado del caso | Código para pegar |
|---|---|---|---|---|---|
| 1 | ¿Puede llegar el envío a la zona Norte? | **P** | **BFS** | Problema de decisión | `simulador/p1_bfs.py` |
| 2 | Ruta mínima entre centros de distribución | **P** | **Dijkstra** | Problema de optimización | `simulador/p2_dijkstra.py` |
| 3 | Máximo de camiones hacia clientes | **P** | **Edmonds–Karp** | Problema de optimización | `simulador/p3_edmonds_karp.py` |
| 4 | Comparar topologías equivalentes | **NP** | **Búsqueda exhaustiva de permutaciones** | Problema de decisión | `simulador/n1_isomorfismo.py` |
| 5 | ¿Tiene N un factor en este intervalo? | **NP** | **Prueba por división exhaustiva** | Problema de decisión | `simulador/n2_factor.py` |
| 6 | ¿Existe exponente x que produzca h? | **NP** | **Búsqueda exhaustiva con exponenciación modular** | Problema de decisión | `simulador/n3_log_discreto.py` |
| 7 | ¿La topología tiene una simetría? | **NP** | **Permutaciones + verificación de adyacencia** | Problema de decisión | `simulador/n4_automorfismo.py` |
| 8 | ¿Hay una asignación que cumpla todas las reglas? | **NP-completo** | **DPLL / retroceso con poda** | Problema de decisión | `simulador/c1_sat.py` |
| 9 | ¿Existe una ruta hamiltoniana dentro del presupuesto? | **NP-completo** | **Backtracking / enumerar permutaciones** | Problema de decisión | `simulador/c2_tsp.py` |
| 10 | ¿Bastan k almacenes para cubrir todas las zonas? | **NP-completo** | **Backtracking / ramificación** | Problema de decisión | `simulador/c3_vertex_cover.py` |

Cuidado con las opciones parecidas del desplegable. "Enumeración exhaustiva de permutaciones" **no** es la que el simulador acepta en el correo 4; la correcta es "Búsqueda exhaustiva de permutaciones". En el correo 7, "Búsqueda con verificación de adyacencia" tampoco cuenta; hay que elegir "Permutaciones + verificación de adyacencia". En el 8, "Enumeración de asignaciones" no vale y la opción es "DPLL / retroceso con poda". En el 10, "Enumeración de subconjuntos" no vale y la opción es "Backtracking / ramificación".

El campo *Estado del caso* no se autocorrige. Para P2 y P3 marcamos optimización, porque el correo pide el valor mínimo o máximo, y en la ficha explicamos su versión de decisión.

Al terminar, usen **Informe → Descargar .txt** y guarden el archivo en `docs/informe_simulador.txt` del repositorio. El progreso queda guardado en el navegador (localStorage), así que conviene hacerlo desde el mismo equipo.

## Textos cortos para los campos (copiar y pegar)

**1 · P1.** *Computabilidad:* Sí existe un procedimiento efectivo. BFS visita cada vértice a lo sumo una vez (conjunto de visitados), así que tras V extracciones la cola se vacía: termina con Sí al alcanzar Norte o con No al agotar la cola. Respuesta: Sí, Durán→Quito→Norte. *Complejidad:* entrada G = (V, E) como lista de adyacencia. Tiempo O(V+E) porque cada vértice entra a la cola una vez y cada arista se revisa una vez; espacio O(V) por la cola, los visitados y los padres.

**2 · P2.** *Computabilidad:* computable y decidible en su versión "¿costo ≤ K?". Cada vértice se cierra una sola vez y el heap recibe ≤ E+1 inserciones, así que termina. Requiere pesos ≥ 0: con un peso negativo un nodo cerrado podría mejorar después (en ese caso habría que usar Bellman–Ford). Resultado: 8 h, con empate Quito→Ambato→Guayaquil y Quito→Latacunga→Guayaquil; se guardan dist[] y pred[] para reconstruir. *Complejidad:* O((V+E) log V) de tiempo con heap binario y lista de adyacencia; O(V+E) de espacio.

**3 · P3.** *Computabilidad:* termina porque cada camino aumentante (hallado con BFS) sube el flujo en ≥ 1 con capacidades enteras, y Edmonds–Karp hace O(V·E) aumentos independientemente de las capacidades. Flujo máximo = 10 camiones/día, certificado por el corte {Quito→Clientes 4, Guayaquil→Clientes 6}. La salida de planta (12) no es el flujo real. *Complejidad:* O(V·E²) de tiempo, O(V+E) de espacio por el grafo residual.

**4 · N1.** *Computabilidad:* decidible porque hay n! biyecciones finitas y se verifica cada una. Certificado para el "Sí": la biyección p; se verifica en O(n²) comprobando A[i][j] = B[p(i)][p(j)]. Por lo tanto está en NP, sin que eso implique que sea NP-completo. Resultado: Sí, p = [1,0,2]. *Complejidad:* búsqueda O(n!·n²), verificación O(n²), espacio O(n²).

**5 · N2.** *Computabilidad:* decidible porque hay B−1 candidatos finitos. Certificado d; se verifica con 2 ≤ d ≤ B y N mod d = 0, una sola división, en O(L²) con L = log N: polinómico, así que está en NP. Resultado: d = 7. *Complejidad:* búsqueda O(B·L²), exponencial en el tamaño binario (B ≈ 2^{log B}); verificación O(L²); espacio O(L).

**6 · N3.** *Computabilidad:* decidible porque hay B+1 candidatos. Certificado x; se verifica con pow(g, x, p) por cuadrados repetidos en O(log B·(log p)²): polinómico, así que está en NP. Resultado: x = 6. *Complejidad:* búsqueda O(B·(log p)²), exponencial en log B; verificación polinómica; espacio O(log p).

**7 · N4.** *Computabilidad:* decidible al enumerar las n!−1 permutaciones no identidad. Si ninguna preserva las adyacencias, se agotó un espacio finito y la respuesta es No. Certificado: la permutación, verificable en O(n²), así que está en NP. Resultado: p = [0,2,1]. *Complejidad:* O(n!·n²) de búsqueda, O(n²) de verificación.

**8 · C1.** *Computabilidad:* decidible porque hay 2ⁿ asignaciones finitas. DPLL termina porque cada rama fija ≥ 1 variable. Está en NP (la asignación se verifica en O(m)) y es NP-completo por Cook–Levin y SAT ≤p 3-SAT. Resultado: satisfacible (por ejemplo R1M=V, R2M=F, S1M=F, AND=V, EXT=V; el script `simulador/c1_sat.py`, sin regla de literal puro, devuelve otra asignación igualmente válida, con S1M=V). *Complejidad:* O(2ⁿ·m) en el peor caso; verificación O(m); espacio O(n·m).

**9 · C2.** *Computabilidad:* decidible porque hay (n−1)! recorridos. La versión de decisión es "¿costo ≤ L?" y no "el recorrido mínimo". Está en NP (se verifica en O(n)) y es NP-completo por HAM-CYCLE ≤p TSP (peso 1 si hay arista, 2 si no, L = n). Resultado: Planta→Quito→Guayaquil→Planta = 15 ≤ 20. *Complejidad:* O(n!·n) de búsqueda; Held–Karp O(n²2ⁿ) para la optimización; verificación O(n).

**10 · C3.** *Computabilidad:* decidible porque hay ≤ 2^V subconjuntos. Está en NP (se verifica que |S| ≤ k y que toda arista tenga un extremo en S, en O(V+E)) y es NP-completo por 3-SAT ≤p VC (Karp) e IS ≤p VC (V∖I). Resultado: S = {B} con k = 1. *Complejidad:* O(2^V·E) exacto; la 2-aproximación cuesta O(V+E); verificación O(V+E).
