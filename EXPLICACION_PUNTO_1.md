# Explicación del Punto 1: Analizador Sintáctico Recursivo Lógico-Aritmético

Este componente implementa un analizador sintáctico descendente recursivo en Python. Su objetivo es procesar expresiones que mezclan lógica, comparaciones y aritmética, respetando las prioridades matemáticas y computacionales.

## 1. Fundamentos Teóricos

### Gramática y Prioridades
El analizador utiliza una gramática de 33 producciones diseñada para procesar la cadena de entrada de menor a mayor precedencia. Esto asegura que, por ejemplo, las potencias se evalúen antes que las multiplicaciones, y estas antes que las sumas.

1.  **Nivel Lógico:** OR (`|`) y AND (`&`).
2.  **Nivel Relacional:** Comparadores como `==`, `!=`, `<`, `>`, `<=`, `>=`.
3.  **Nivel Aritmético:** Operaciones estándar `+`, `-`, `*`, `/`.
4.  **Nivel de Potencia:** Operador `^` (con asociatividad por la derecha).
5.  **Nivel Atómico:** Paréntesis y números.

### Reglas Semánticas Específicas
-   **Validación de Operandos Lógicos:** El código verifica que los operandos de `&` y `|` sean resultados booleanos de una comparación.
-   **Restricción Relacional:** Impide expresiones como `5 < 10 < 20`, forzando al programador a usar `5 < 10 & 10 < 20`.

---

## 2. Estructura del Código

El proyecto se divide en módulos claros:

-   **`lexico.py` / `elemento.py`:** Se encargan de transformar la cadena de texto en una secuencia de tokens entendibles por el parser. Reconocen números decimales complejos y gestionan símbolos.
-   **`no_terminal.py`:** Define la clase `NoTerminal`, que actúa como el contenedor de atributos. Crucialmente, incluye el atributo `relacional` para controlar el flujo de tipos.
-   **`parser_recursivo.py`:** Contiene la clase `ParserRecursivo`. Cada regla de la gramática se traduce en un método (`proc_...`). El flujo es:
    -   **Match:** Se verifica el símbolo actual.
    -   **Llamada:** Se invoca a otros métodos para las subexpresiones.
    -   **Acción:** Se ejecutan métodos de cálculo (`suma`, `p_comparar`) que sintetizan el resultado.

---

## 3. Funcionamiento Interno

Cuando el parser recibe una cadena:
1.  Limpia la entrada y genera los tokens.
2.  Inicia el descenso desde `proc_s` (símbolo inicial).
3.  A medida que consume la entrada, "arma" el árbol de sintaxis de forma implícita mediante las llamadas a funciones.
4.  Si encuentra una inconsistencia (ej. cerrar un paréntesis que no se abrió), lanza un `SyntaxError`.
5.  Al finalizar, si el símbolo de fin de cadena (`¬`) es alcanzado con éxito, entrega el valor final calculado.
