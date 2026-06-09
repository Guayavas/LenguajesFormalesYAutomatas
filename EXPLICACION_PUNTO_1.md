# Explicación del Punto 1: Analizador Sintáctico Recursivo Lógico-Aritmético

Este componente implementa un analizador sintáctico descendente recursivo para procesar expresiones que combinan operadores aritméticos, relacionales y lógicos, cumpliendo con los requisitos de precedencia y validación de tipos.

## 1. Fundamentos Teóricos

### La Gramática
Se utiliza una gramática LL(1) extendida con un total de 33 producciones. El diseño de la gramática garantiza el cumplimiento de los niveles de precedencia, procesando las operaciones desde la menor a la mayor prioridad:

1.  **Operadores Lógicos:** `OR` (`|`) y luego `AND` (`&`).
2.  **Operadores Relacionales:** `<`, `>`, `<=`, `>=`, `==`, `!=`.
3.  **Operadores Aritméticos:** Suma (`+`) y Resta (`-`), seguidos de Multiplicación (`*`) y División (`/`).
4.  **Potenciación:** Operador `^` con asociatividad por la derecha.
5.  **Paréntesis:** Agrupación para alterar la precedencia natural.

### Restricciones Semánticas
El analizador no solo verifica la estructura (sintaxis), sino también el significado (semántica):
-   **Validación de Tipo Lógico:** Los operadores `&` y `|` exigen que sus operandos sean resultados de expresiones relacionales. Por ejemplo, `(5 > 3) & (2 < 4)` es válido, pero `5 & 6` generará un error.
-   **No Relacionales Consecutivos:** La gramática impide encadenar comparaciones como `6 > 10 > 50`, obligando al uso de operadores lógicos intermedios.

---

## 2. Implementación Técnica en Python

El código se estructura en varias clases que colaboran para el análisis:

### `Elemento` (`elemento.py`)
Representa la unidad mínima de información (token). Almacena el tipo de token (ej. 'i' para números, '+' para operadores) y su valor numérico asociado.

### `Lexico` (`lexico.py`)
Funciona como el contenedor de la lista de tokens que se extraen de la cadena de entrada.

### `NoTerminal` (`no_terminal.py`)
Es la clase encargada de gestionar los atributos durante el análisis:
-   `valor`: Almacena el resultado numérico de las operaciones.
-   `valor_logico`: Almacena el resultado booleano (`True`/`False`).
-   `relacional`: Un indicador booleano que marca si un valor proviene de una comparación, permitiendo validar las reglas de los operadores lógicos.

### `ParserRecursivo` (`parser_recursivo.py`)
Es el corazón del analizador:
1.  **Análisis Léxico:** Implementa un autómata que limpia espacios, agrupa dígitos en números decimales y genera los tokens.
2.  **Métodos de Descenso (`proc_...`):** Cada regla de la gramática tiene un método Python asociado (ej. `proc_s`, `proc_elo`, `proc_e`). Estos se llaman recursivamente siguiendo la estructura de la expresión.
3.  **Acciones Semánticas:** Métodos internos (`suma`, `resta`, `p_comparar`, `p_relacional`) que calculan los resultados y lanzan errores si se detectan operaciones inválidas (como sumar un número con un booleano).

---

## 3. Flujo de Ejecución

1.  **Entrada:** Se recibe una cadena como `((5.5 / 3) + 10) > 20 & 20.5 < 10`.
2.  **Tokenización:** `analisis_lexico()` descompone la cadena en objetos `Elemento`.
3.  **Inicio:** Se llama a `proc_s`, que desencadena la cadena de llamadas recursivas.
4.  **Procesamiento:** Los métodos consumen tokens (`avance()`) y calculan valores parciales.
5.  **Resultado:** Si la cadena se consume totalmente (`¬`) sin errores, se imprime el resultado final (numérico o lógico).
