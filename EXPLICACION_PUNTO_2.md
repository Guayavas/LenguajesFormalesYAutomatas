# Explicación del Punto 2: Analizador Sintáctico por Pila (Versión Atributos Granulares)

Este componente implementa un analizador sintáctico no recursivo para expresiones aritméticas. La versión actual del código utiliza un sistema de atributos altamente detallado para generar simultáneamente cuatro representaciones de la expresión.

## 1. Fundamentos Teóricos: Atributos por Separado

A diferencia de versiones anteriores donde un solo nodo de la pila contenía toda la información, esta implementación separa los flujos de datos en cuatro categorías independientes en la pila:
1.  **Valor Numérico (`Val`):** El cálculo matemático.
2.  **Infija (`Inf`):** Cadenas con paréntesis (ej. `(2+3)`).
3.  **Postfija (`Post`):** Notación polaca inversa (ej. `2 3 +`).
4.  **Prefija (`Pre`):** Operadores antes que operandos (ej. `+ 2 3`).

Cada regla de producción ahora expande la pila con múltiples atributos heredados y sintetizados para cada una de estas categorías.

---

## 2. Implementación Técnica y Gestión de Pila

### `NoTerminal` y Direccionamiento
Cada nodo en la pila utiliza el atributo `direc` como un puntero. Cuando un símbolo de acción termina su cálculo, mira en `direc` para saber en qué posición exacta de la pila debe escribir el resultado.

### Método Clave: `reemplazar_lista_con_operacion`
Debido a la gran cantidad de atributos (una sola expansión de suma puede involucrar hasta 30 nodos en la pila), el código utiliza este método auxiliar. Su función es:
-   Extraer los valores heredados actuales de la pila.
-   Limpiar los nodos viejos.
-   Apilar el nuevo conjunto de nodos: subexpresión derecha, 4 símbolos de acción independientes (`sumVal`, `sumInf`, etc.) y la nueva lista acumuladora.
-   Configurar los "punteros" (`direc`) para que los datos fluyan correctamente de un nodo a otro.

### Símbolos de Acción Específicos
En lugar de una única acción `{suma}`, el parser ahora despacha acciones granulares:
-   `sumVal`: Suma los valores numéricos de dos posiciones.
-   `sumInf`: Concatena cadenas con el formato `(izq + der)`.
-   `sumPost`: Concatena para formato postfijo.
-   `sumPre`: Concatena para formato prefijo.

---

## 3. Flujo de Trabajo Detallado

1.  **Expansión Inicial:** El símbolo `[S]` se expande en 10 nodos iniciales (4 heredados, la acción `resul`, 4 sintetizados y `[E]`).
2.  **Propagación:** A medida que se reconoce la cadena, los valores de los números (`I`) se copian a múltiples destinos en la pila.
3.  **Cálculo en Cascada:** Al llegar a un operador como `*`:
    -   Se apilan las acciones de multiplicación (`mulVal`, `mulInf`, etc.).
    -   Cada una toma sus operandos de la pila cuando están listos.
    -   El resultado se "envía" a la dirección del siguiente atributo.
4.  **Consolidación:** Al final, la acción `resul` toma los 4 resultados finales de la base de la pila y los imprime.

### Ejemplo de Pila en Acción:
Para una suma simple, la pila puede crecer significativamente para mantener el rastro de las 4 notaciones por separado, asegurando que el parser sea una representación fiel de una máquina de pila con atributos granulares.
