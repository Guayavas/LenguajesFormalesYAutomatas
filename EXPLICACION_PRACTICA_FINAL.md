# Resumen de la Práctica Final

Este documento vincula los requerimientos académicos planteados por el profesor Nelson Jaramillo Enríquez con las soluciones técnicas implementadas en este repositorio.

## 1. Objetivos Generales

La práctica evalúa el diseño y construcción de analizadores sintácticos para lenguajes definidos por gramáticas formales, dividiéndose en dos metodologías distintas:

### Analizador Sintáctico Recursivo (Punto 1 - 8%)
Construcción de un parser descendente que utiliza llamadas a funciones recursivas para navegar la gramática.
-   **Dominio:** Expresiones lógico-aritméticas.
-   **Reto:** Gestión de niveles de precedencia complejos y validación semántica de tipos (booleano vs numérico).

### Analizador Sintáctico No Recursivo (Punto 2 - 7%)
Construcción de un parser basado en una tabla de control y una pila explícita.
-   **Dominio:** Expresiones aritméticas avanzadas.
-   **Reto:** Implementación de gramáticas con atributos para la traducción simultánea a múltiples formatos (valor, infija, postfija y prefija).

---

## 2. Contenido del Repositorio

El proyecto se organiza en dos carpetas independientes:

-   **`/PUNTO 1`**: Contiene la solución recursiva. Incluye un sistema de análisis léxico propio y un parser de 33 producciones que implementa operadores como `AND`, `OR`, potencias y comparaciones relacionales.
-   **`/PUNTO 2`**: Contiene la solución por pila. Utiliza una arquitectura de nodos en la pila que permite la propagación de atributos heredados y sintetizados, facilitando la generación de cadenas de texto en diferentes notaciones.

## 3. Guía de Documentación

Para profundizar en el funcionamiento de cada punto, se recomienda leer:
-   `EXPLICACION_PUNTO_1.md`: Detalles técnicos de la recursión y precedencia.
-   `EXPLICACION_PUNTO_2.md`: Detalles técnicos de la pila y los atributos.
-   `Practica_Final.md`: Enunciado original con las tablas de selección y control.
-   `GRAMÁTICA PUNTO 2 FINAL.md`: Especificación de las reglas de copia y acciones semánticas para el punto 2.
