# Explicación de la Práctica Final

Este documento resume los objetivos de la **Práctica Final** definidos por el profesor Nelson Jaramillo Enríquez y cómo se materializan en el código entregado en este repositorio.

## 1. Objetivos de la Práctica

La práctica se divide en dos grandes desafíos de implementación utilizando el lenguaje **Python**:

### Punto 1: Analizador Sintáctico Recursivo (8%)
El objetivo principal era construir un analizador descendente recursivo capaz de procesar una gramática compleja que integra:
-   **Expresiones Aritméticas:** Suma, resta, multiplicación, división y potencia.
-   **Expresiones Relacionales:** Comparaciones como `=`, `!=`, `<`, `>`, `<=`, `>=`.
-   **Expresiones Lógicas:** Operadores `AND` (`&`) y `OR` (`|`).

**Requisito clave:** Respetar estrictamente los niveles de precedencia y las reglas de tipado (ej. los operadores lógicos solo pueden actuar sobre resultados de comparaciones relacionales).

### Punto 2: Analizador Sintáctico No Recursivo por Pila (7%)
El objetivo era implementar un analizador que utilizara una **pila** (método no recursivo) para procesar expresiones aritméticas. La complejidad adicional de este punto radica en el uso de **gramática con atributos** para generar cuatro resultados simultáneos:
1.  El valor numérico de la expresión.
2.  La representación en notación **infija**.
3.  La representación en notación **postfija**.
4.  La representación en notación **prefija**.

---

## 2. Estructura de la Solución Entregada

El repositorio organiza estas soluciones en dos carpetas principales, cada una con su propia lógica de análisis léxico y sintáctico:

-   **`/PUNTO 1`**: Contiene la solución al analizador recursivo.
    -   Implementa la gramática de 33 producciones.
    -   Incluye validaciones semánticas para evitar mezclar tipos lógicos y aritméticos incorrectamente.
    -   Permite el uso de paréntesis y números decimales.

-   **`/PUNTO 2`**: Contiene la solución al analizador por pila.
    -   Utiliza una tabla de control para decidir las expansiones en la pila.
    -   Implementa símbolos de acción que concatenan cadenas para construir las diferentes notaciones (prefija, postfija e infija) a medida que se vacía la pila.
    -   Usa atributos heredados y sintetizados para propagar los resultados parciales.

## 3. Documentación Complementaria
Para entender los detalles técnicos de cada solución, consulte los siguientes archivos:
-   `EXPLICACION_PUNTO_1.md`
-   `EXPLICACION_PUNTO_2.md`
-   `GRAMÁTICA PUNTO 2 FINAL.md` (Detalle de los atributos y símbolos de acción del punto 2).
-   `Practica_Final.md` (Enunciado original del profesor).
