# Explicación del Punto 2: Analizador Sintáctico por Pila (No Recursivo)

Este componente implementa un analizador sintáctico no recursivo para expresiones aritméticas, utilizando una pila para el control y el manejo de atributos.

## 1. Fundamentos Teóricos

### Gramática con Atributos
A diferencia del Punto 1, este analizador se enfoca en generar múltiples representaciones de la misma expresión aritmética:
1.  **Valor numérico:** El resultado de calcular la operación.
2.  **Notación Infija:** La expresión estándar con paréntesis para asegurar precedencia (ej. `(2+3)`).
3.  **Notación Postfija:** Notación polaca inversa (ej. `2 3 +`).
4.  **Notación Prefija:** Operadores antes que los operandos (ej. `+ 2 3`).

Para lograr esto, la gramática incorpora:
-   **Atributos Heredados (`i1, i2...`):** Llevan información hacia abajo o hacia la derecha en el árbol de análisis.
-   **Atributos Sintetizados (`s1, s2...`):** Devuelven el resultado calculado hacia los niveles superiores.
-   **Símbolos de Acción:** Marcas en la gramática que disparan cálculos específicos cuando llegan al tope de la pila.

---

## 2. Implementación Técnica en Python

El sistema utiliza una arquitectura basada en una pila de objetos `NoTerminal`.

### `NoTerminal` (`no_terminal.py`)
Es la clase más compleja del Punto 2. Cada nodo en la pila puede representar:
-   Un símbolo no terminal (ej. `[E]`, `[T]`).
-   Un terminal (ej. `(` o `)`).
-   Un atributo (donde se guardan resultados parciales).
-   Un símbolo de acción (ej. `{suma}`, `{respuesta}`).

Contiene los campos `valor`, `infija`, `postfija` y `prefija`. El campo `direc` es crucial: indica la posición en la pila donde un atributo debe escribir su resultado una vez calculado.

### `Analizador` (`analizador.py`)
Proporciona la estructura de datos de la pila y métodos para manipularla (`adicionar_nodo`, `remove_nodo`, `getnode`).

### `ParserPila` (`parser_pila.py`)
Es el motor de ejecución. Funciona mediante un bucle principal que consulta la **Tabla de Control**:
1.  Mira el símbolo actual de la entrada y el tope de la pila.
2.  Si el tope es un **No Terminal**: Lo expande según la regla de producción correspondiente, insertando los nuevos símbolos y atributos en la pila.
3.  Si el tope es un **Terminal**: Valida que coincida con la entrada y lo elimina de la pila.
4.  Si el tope es un **Símbolo de Acción**: Ejecuta la lógica asociada (ej. el método `suma()` toma operandos de la pila, calcula las 4 representaciones y escribe el resultado en la dirección indicada por el atributo sintetizado).

---

## 3. Flujo de Trabajo

1.  **Inicialización:** Se coloca el símbolo inicial `[S]` y un fondo de pila `v`.
2.  **Expansión:** La pila crece con no terminales y atributos. Por ejemplo, `[E]` se reemplaza por `[T]`, `s2`, `[E-L]`, `i1`, `s3`.
3.  **Cálculo:** Cuando un número `I` es reconocido, se guarda su valor en la dirección del atributo que lo espera.
4.  **Reducción:** A medida que los símbolos de acción llegan al tope, se realizan las operaciones. Por ejemplo, `{suma}` toma los valores de `i2` e `i3`, crea las cadenas de texto para las notaciones y guarda todo en `s3`.
5.  **Finalización:** El símbolo `{respuesta}` imprime los cuatro resultados finales almacenados en el atributo raíz.

### Ejemplo de Salida:
Para `3 + 2 * 4`, el sistema mostrará la pila paso a paso y finalmente:
- **Resultado:** `11.0`
- **Infija:** `(3+(2*4))`
- **Postfija:** `3 2 4 * +`
- **Prefija:** `+ 3 * 2 4`
