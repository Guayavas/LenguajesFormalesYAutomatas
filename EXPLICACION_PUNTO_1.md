# Explicación del Punto 1: Analizador Sintáctico Recursivo Lógico-Aritmético

Este componente implementa un analizador sintáctico descendente recursivo para procesar expresiones que combinan operadores aritméticos, relacionales y lógicos.

## 1. Fundamentos Teóricos

### La Gramática
Se utiliza una gramática LL(1) extendida con 33 producciones. El diseño de la gramática garantiza el cumplimiento de los niveles de precedencia, procesando de "afuera hacia adentro" desde el operador con menor prioridad hasta el de mayor prioridad:

1.  **Operadores Lógicos:** OR (`|`), luego AND (`&`).
2.  **Operadores Relacionales:** `<`, `>`, `<=`, `>=`, `==`, `!=`.
3.  **Operadores Aritméticos:** Suma (`+`) y Resta (`-`), seguidos de Multiplicación (`*`) y División (`/`).
4.  **Potenciación:** Operador `^` con asociatividad por la derecha.
5.  **Paréntesis:** Agrupación de expresiones.

### Restricciones de Dominio
La gramática impone reglas semánticas estrictas:
- **Operandos Lógicos:** Los operadores `&` y `|` solo aceptan resultados de expresiones relacionales (ej. `5 > 3 & 2 < 4` es válido, pero `5 & 6` no lo es).
- **Relacionales Consecutivos:** No se permite `6 > 10 > 50`. Debe usarse `6 > 10 & 10 > 50`.

---

## 2. Implementación Técnica en Python

El código está organizado en las siguientes clases:

### `Elemento` (`elemento.py`)
Representa un token. Almacena el tipo (ej. 'i' para número, '+' para operador) y su valor real si es un número.

### `Lexico` (`lexico.py`)
Actúa como un contenedor de la lista de tokens generada por el análisis léxico.

### `NoTerminal` (`no_terminal.py`)
Es la estructura de datos para los atributos. Maneja:
- `valor`: El resultado numérico.
- `valor_logico`: El resultado booleano.
- `relacional`: Un flag booleano que indica si el valor es producto de una comparación. Esto es vital para validar que los operadores lógicos reciban operandos correctos.

### `ParserRecursivo` (`parser_recursivo.py`)
Es el núcleo del sistema. Contiene:
1.  **Análisis Léxico:** Un autómata que recorre la cadena, ignora espacios, reconoce números decimales (con punto o coma) y genera la lista de tokens.
2.  **Métodos de Procesamiento (`proc_...`):** Cada producción de la gramática tiene un método correspondiente (ej. `proc_s`, `proc_elo`, `proc_el2`, etc.). Estos métodos realizan el descenso recursivo basándose en el símbolo actual (`self.sim`).
3.  **Acciones Semánticas:** Métodos como `suma`, `resta`, `p_comparar`, `p_relacional` que realizan los cálculos y validaciones de tipo en tiempo de ejecución.

---

## 3. Flujo de Ejecución

1.  Se recibe la cadena (ej. `((5.5 / 3) + 10) > 20 & 20.5 < 10`).
2.  Se ejecuta `analisis_lexico()` para convertir la cadena en una lista de objetos `Elemento`.
3.  Se inicia la recursión con `proc_s`.
4.  A medida que la recursión sube (sintetiza), se ejecutan las operaciones matemáticas o lógicas.
5.  Si al final la cadena se consume totalmente (`¬`) y no hay errores de sintaxis o tipo, se entrega el resultado final.

### Ejemplo de Salida:
Para la expresión `(25.5 + 30.2) + 50`, el parser imprimirá:
- Los pasos del léxico.
- El resultado numérico: `105.7`.
