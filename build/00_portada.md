---
title: "LOGISTPULSE: decisiones, algoritmos y límites computacionales"
subtitle: "Deber 2 · Teoría de la Computación · Universidad San Francisco de Quito"
author: "Equipo: Edison Estrella · Integrante 2 · Integrante 3 · Integrante 4"
date: "Quito, 2026"
lang: es
---

# Resumen

Este informe fundamenta formalmente tres procesos de LOGISTPULSE (pedido, reserva y orden de compra) como autómatas finitos deterministas, probados en JFLAP con 28 secuencias. También modela la planta como un grafo ponderado no dirigido y calcula la ruta del AMR con Dijkstra; la ruta mínima R→D mide 11 m y la ruta de la figura empata con otra. Diseña e implementa la selección FEFO y la regla de reposición con su análisis de terminación y Big-O, y clasifica los diez correos del simulador por nivel de evidencia: 3 en P con algoritmo polinómico, 4 en NP con certificado y verificador, y 3 NP-completos con reducción. Todo el código está en el repositorio, junto con 128 pruebas reproducibles (normales, límite e inválidas). La última sección distingue decidibilidad, computabilidad y complejidad, y contrasta una búsqueda finita impracticable con el problema de la parada.

**Repositorio:** `<pegar aquí el enlace de GitHub>` · release `v1.0`

