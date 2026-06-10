# Resumen de la Práctica Final - Lenguajes Formales

Este repositorio contiene la solución a un taller integral de diseño de compiladores, enfocándose en la fase de análisis sintáctico. El objetivo es demostrar la capacidad de procesar gramáticas LL(1) mediante dos enfoques fundamentales: recursivo y basado en pila.

## 1. Desafíos Implementados

### Punto 1: Análisis Recursivo (Lógica y Aritmética)
Se implementó un parser que maneja expresiones híbridas. El mayor reto técnico aquí fue la gestión de la precedencia de operadores, asegurando que las comparaciones relacionales y las operaciones lógicas se ejecuten en el orden correcto dentro de un flujo puramente funcional/recursivo.

### Punto 2: Análisis por Pila (Traducción de Notaciones)
Este punto utiliza una máquina de pila no recursiva. La complejidad radica en el uso de **Gramática con Atributos Granulares**. El parser no solo calcula el valor de una expresión, sino que "traduce" la entrada a tres formatos adicionales (infijo, postfijo y prefijo) de manera simultánea mediante la propagación de atributos en la pila.

---

## 2. Organización del Proyecto

-   **`/PUNTO 1`**: Carpeta de la solución recursiva.
    -   *Fichero clave:* `parser_recursivo.py`.
-   **`/PUNTO 2`**: Carpeta de la solución por pila.
    -   *Fichero clave:* `parser_pila.py` (usa un sistema avanzado de direccionamiento de atributos).

## 3. Documentación de Apoyo

Para comprender a fondo la arquitectura técnica de cada solución, se han creado los siguientes manuales:
-   `EXPLICACION_PUNTO_1.md`: Guía sobre recursión y manejo de tipos.
-   `EXPLICACION_PUNTO_2.md`: Guía sobre la gestión de atributos granulares en la pila.
-   `Practica_Final.md`: Enunciado original con requerimientos académicos.
-   `GRAMÁTICA PUNTO 2 FINAL.md`: Definición teórica de las reglas de traducción para el punto 2.
