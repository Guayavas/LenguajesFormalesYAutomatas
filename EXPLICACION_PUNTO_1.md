# Explicación del Punto 1: Analizador Sintáctico Recursivo Lógico-Aritmético

Este componente implementa un analizador sintáctico descendente recursivo en Python. Su objetivo es procesar expresiones que combinan lógica, comparaciones relacionales y aritmética, respetando estrictamente los niveles de precedencia definidos en la teoría de lenguajes formales.

## 1. Fundamentos Teóricos

### Gramática y Jerarquía de Operadores
El analizador se basa en una gramática de **33 producciones** diseñada para procesar la entrada desde los niveles de menor precedencia hacia los de mayor precedencia. Esto garantiza que el árbol de derivación (y por ende el cálculo) sea matemáticamente correcto.

El orden de evaluación (de menor a mayor prioridad) es:
1.  **Nivel Lógico OR (`|`):** Procesado en `proc_elo` y `proc_elol`.
2.  **Nivel Lógico AND (`&`):** Procesado en `proc_el2` y `proc_el2l`.
3.  **Nivel Relacional:** Operadores `<`, `>`, `<=`, `>=`, `==`, `!=`. Procesados en `proc_er` y `proc_erl`.
4.  **Nivel Aritmético Aditivo:** Suma (`+`) y Resta (`-`). Procesados en `proc_e` y `proc_el`.
5.  **Nivel Aritmético Multiplicativo:** Multiplicación (`*`) y División (`/`). Procesados en `proc_t` y `proc_tl`.
6.  **Nivel de Potencia (`^`):** Procesado en `proc_p` y `proc_pl`. En esta implementación, la potencia es **asociativa por la izquierda**.
7.  **Nivel Atómico:** Paréntesis `()` y números (identificador `i`). Procesados en `proc_f`.

---

## 2. Gestión de Atributos y Tipos

La clase `NoTerminal` en `no_terminal.py` es fundamental para el funcionamiento del parser. Maneja tres estados clave:
-   **`valor`:** Almacena el resultado numérico del cálculo.
-   **`valor_logico`:** Almacena el resultado booleano (`True`/`False`).
-   **`relacional`:** Un indicador booleano que determina si el valor actual es resultado de una operación lógica/relacional o aritmética.

### Validaciones Semánticas
El parser no solo verifica la sintaxis, sino también la validez semántica de los operandos:
-   **`p_relacional`:** Asegura que los operandos de `&` y `|` sean de tipo lógico (vengan de una comparación). Esto prohíbe expresiones como `5 & 6`.
-   **`p_comparar`:** Asegura que los operandos de una comparación relacional sean numéricos.
-   **`validar_numerico`:** Método invocado en todas las operaciones aritméticas (`suma`, `resta`, etc.) para garantizar que no se intenten operar valores lógicos aritméticamente.

---

## 3. Estructura de la Implementación

-   **`lexico.py` / `elemento.py`:** Realizan el análisis léxico. El léxico es capaz de reconocer números decimales (usando punto `.` o coma `,`) y transformarlos en un token único `i` con su valor real.
-   **`parser_recursivo.py`:** Es el corazón del proyecto.
    -   Utiliza una estrategia de **"Match y Avance"** para consumir tokens.
    -   Implementa el descenso recursivo mediante métodos `proc_...` que se llaman entre sí siguiendo la gramática.
    -   Cada método recibe objetos `NoTerminal` para heredar y sintetizar atributos (como el resultado del cálculo).
-   **`main.py`:** Punto de entrada que permite probar el analizador con diferentes cadenas, mostrando el proceso de reconocimiento y el resultado final.

---

## 4. Flujo de Ejecución

1.  **Tokenización:** La cadena de entrada se convierte en una lista de objetos `Elemento`.
2.  **Descenso Inicial:** Se llama a `proc_s`, que a su vez inicia la cadena de llamadas recursivas.
3.  **Cálculo Dinámico:** A medida que la recursión retorna (ascenso en el árbol), se ejecutan las acciones semánticas (`suma`, `mul`, `p_comparar`, etc.) que calculan los valores finales.
4.  **Finalización:** Si se alcanza el símbolo de fin de cadena `¬` sin errores, se entrega el resultado (numérico o lógico). Si hay un error de sintaxis o de tipos, se lanza un `SyntaxError`.
