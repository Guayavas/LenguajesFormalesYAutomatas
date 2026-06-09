# Explicación del Punto 2: Analizador Sintáctico por Pila (No Recursivo)

Este componente implementa un analizador sintáctico no recursivo para expresiones aritméticas. Su principal característica es el uso de una pila de control y la gestión de múltiples atributos para generar diversas representaciones de la expresión.

## 1. Fundamentos Teóricos

### Gramática con Atributos y Múltiples Salidas
A diferencia de un evaluador simple, este analizador genera cuatro resultados simultáneos:
1.  **Valor Numérico:** El cálculo real de la expresión aritmética.
2.  **Notación Infija:** La forma estándar (ej. `(2+3)`).
3.  **Notación Postfija:** Notación polaca inversa, usada en muchas calculadoras (ej. `2 3 +`).
4.  **Notación Prefija:** El operador precede a los operandos (ej. `+ 2 3`).

Para lograrlo, la gramática utiliza:
-   **Atributos Heredados (`i1, i2...`):** Pasan información hacia la derecha o hacia niveles inferiores de la pila.
-   **Atributos Sintetizados (`s1, s2...`):** Devuelven el resultado calculado hacia niveles superiores.
-   **Símbolos de Acción:** Marcas especiales en la gramática que ejecutan lógica de cálculo cuando llegan al tope de la pila.

---

## 2. Implementación Técnica en Python

El sistema utiliza una arquitectura orientada a objetos para simular el comportamiento de un autómata de pila:

### `NoTerminal` (`no_terminal.py`)
Es el componente más versátil. Un objeto de esta clase en la pila puede representar:
-   Un símbolo no terminal (`[E]`, `[T]`).
-   Un símbolo terminal (`(`, `)`).
-   Un atributo (contenedor de resultados parciales).
-   Un símbolo de acción (`{suma}`, `{mul}`).
Incluye el campo `direc`, que guarda el índice de la pila donde se debe depositar el resultado final de un cálculo.

### `Analizador` (`analizador.py`)
Proporciona la estructura de datos de la pila y los métodos para manipularla (agregar, eliminar o consultar nodos).

### `ParserPila` (`parser_pila.py`)
Es el motor que orquestas el análisis:
1.  **Despacho:** Un bucle evalúa el símbolo de entrada actual y el tope de la pila.
2.  **Expansión:** Si el tope es un No Terminal, se expande según la Tabla de Control, insertando nuevos símbolos y atributos en la pila.
3.  **Consumo:** Si el tope es un Terminal idéntico a la entrada, se elimina de la pila y se avanza en la cadena.
4.  **Ejecución de Acción:** Si el tope es un Símbolo de Acción (ej. `sum`), se llama a la función correspondiente (ej. `self.suma()`) que realiza los cálculos y concatenaciones de texto.

---

## 3. Flujo de Trabajo

1.  **Carga Inicial:** Se coloca el símbolo raíz `[S]` y un fondo de pila `v`.
2.  **Crecimiento de Pila:** La pila se llena con las producciones necesarias para reconocer la expresión.
3.  **Captura de Datos:** Al encontrar un número (`I`), se guarda su valor y lexema en los atributos correspondientes de la pila.
4.  **Reducción y Cálculo:** Cuando los símbolos de acción (como `sum`, `res`, `mul`) llegan al tope, se ejecutan las operaciones matemáticas y la construcción de las cadenas para las notaciones infija, postfija y prefija.
5.  **Finalización:** El símbolo `{resul}` extrae el resultado consolidado del atributo raíz y lo muestra al usuario.

### Ejemplo de Salida para `3 * (2 + 4)`:
El sistema mostrará el estado de la pila en cada paso y finalmente:
- **Resultado:** `18.0`
- **Infija:** `(3*(2+4))`
- **Postfija:** `3 2 4 + *`
- **Prefija:** `* 3 + 2 4`
