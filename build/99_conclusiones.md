# 6. Conclusiones y supuestos

- Los tres procesos son **lenguajes regulares**: un AFD con δ parcial (y un sumidero implícito) basta para aceptar historiales legales y rechazar transiciones imposibles. La decisión de modelado más relevante fue definir F como el conjunto de *cierres legítimos*.
- La ruta del AMR se calcula en tiempo polinómico. Encontramos que la ruta de la figura no es única (hay un empate de 11 m), y por eso explicitamos un criterio de desempate reproducible.
- FEFO y reposición son algoritmos lineales o casi lineales. Su riesgo real está en las **reglas operativas** (lotes vencidos, faltantes, duplicados), no en la complejidad.
- La etiqueta P / NP / NP-completo se sostuvo con **evidencia**: un algoritmo polinómico, un verificador polinómico o una reducción conocida. Pertenecer a NP no implica dureza: GI, el factor acotado y el logaritmo discreto acotado no se conocen como NP-completos.
- Los diez problemas son **decidibles**. Para los NP-completos, la decisión exacta solo es práctica en instancias pequeñas. En tamaños reales se recurre a solucionadores con poda, aproximaciones con garantía o heurísticas cuyas respuestas "Sí" se validan con el verificador.
- **Limitaciones:** los pesos de la planta son estáticos; los costos de las operaciones aritméticas se analizan con la multiplicación escolar; las instancias del simulador son pequeñas y no se usan para extrapolar cotas.

# Referencias

- Sipser, M. (2013). *Introduction to the Theory of Computation* (3.ª ed.). Cengage.
- Cormen, T., Leiserson, C., Rivest, R. y Stein, C. (2022). *Introduction to Algorithms* (4.ª ed.). MIT Press.
- Cook, S. A. (1971). The complexity of theorem-proving procedures. *Proc. 3rd ACM STOC*, 151–158.
- Karp, R. M. (1972). Reducibility among combinatorial problems. En *Complexity of Computer Computations*, 85–103.
- Babai, L. (2016). Graph isomorphism in quasipolynomial time. *Proc. 48th ACM STOC*, 684–697.
- Turing, A. M. (1936). On computable numbers, with an application to the Entscheidungsproblem. *Proc. London Math. Soc.*, 2(42), 230–265.
- JFLAP. https://www.jflap.org/

# Anexo A · Salidas observadas

La salida completa de `python scripts/ejecutar_todo.py` está en `docs/salidas_observadas.txt` del repositorio. La de `python -m pytest -v` (128 pruebas aprobadas) se reproduce con el mismo comando.
