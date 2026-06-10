# Explicación del Punto 2: Analizador Sintáctico por Pila (Atributos Granulares)

Este componente implementa un analizador sintáctico no recursivo (basado en pila) para expresiones aritméticas. La característica principal de esta implementación es el uso de un sistema de **Atributos Granulares**, donde cada pedazo de información viaja en su propia celda dentro de la pila.

## 1. El Concepto de Atributos Granulares

A diferencia de un parser convencional donde un objeto en la pila contiene todos sus atributos, en este diseño cada atributo de un no terminal se apila de forma independiente. Para cada subexpresión, el parser gestiona cuatro flujos de datos simultáneos:
1.  **Valor Numérico (`Val`):** El resultado matemático del cálculo.
2.  **Notación Infija (`Inf`):** Representación estándar con paréntesis.
3.  **Notación Postfija (`Post`):** Operadores después de los operandos.
4.  **Notación Prefija (`Pre`):** Operadores antes de los operandos.

### El Atributo `direc` (Direccionamiento)
Para que los datos fluyan correctamente entre celdas independientes, se utiliza el atributo `direc`. Este actúa como un "puntero" que indica a un símbolo de acción o a un atributo sintetizado en qué posición de la pila debe depositar su resultado una vez calculado.

---

## 2. Mecanismo de Funcionamiento

### La Pila de Control
La pila no solo contiene símbolos gramaticales (como `[E]` o `[T]`), sino también:
-   **Atributos Heredados (`i`):** Valores que bajan o se mueven a la derecha en el árbol.
-   **Atributos Sintetizados (`s`):** Valores que suben en el árbol.
-   **Símbolos de Acción:** Nodos especiales que, al llegar al tope de la pila, ejecutan una operación lógica (ej. `sumVal`, `mulPost`).

### Expansión de Producciones
Cuando el parser encuentra un operador (como `+`), utiliza el método `reemplazar_lista_con_operacion`. Debido a la granularidad, una simple suma expande la pila con casi 30 nodos nuevos, que incluyen:
-   Los 4 resultados de la subexpresión derecha.
-   Los 4 símbolos de acción (uno para cada tipo de notación).
-   Los atributos de la nueva lista acumuladora.
-   La configuración de todos los "punteros" de dirección para asegurar la integridad del cálculo.

---

## 3. Símbolos de Acción Especializados

Para mantener la independencia de los flujos, las acciones se han dividido:
-   **`...Val` (ej. `sumVal`):** Realiza la operación aritmética real.
-   **`...Inf` (ej. `divInf`):** Construye la cadena infija agregando paréntesis: `(izq / der)`.
-   **`...Post` (ej. `expPost`):** Concatena en orden postfijo: `izq der ^`.
-   **`...Pre` (ej. `resPre`):** Concatena en orden prefijo: `- izq der`.

---

## 4. Estructura del Código

-   **`parser_pila.py`:** Contiene la lógica de la máquina de pila, la tabla de control y el despacho de acciones.
-   **`analizador.py`:** Una clase auxiliar que gestiona la lista que actúa como pila, permitiendo manipular nodos por índice.
-   **`no_terminal.py`:** Define la celda básica de la pila, capaz de almacenar un nombre, una dirección de destino (`direc`) y un valor.
-   **`lexico.py` / `elemento.py`:** Proporcionan los tokens. En este punto, el léxico también captura el "lexema" original para construir las cadenas de texto de las notaciones.

## 5. Resultado Final
Al finalizar el procesamiento de la cadena, el símbolo de acción especial `resul` toma los cuatro valores finales de la base de la pila y los presenta al usuario, garantizando que se han generado las cuatro representaciones de forma totalmente síncrona y basada en las reglas de una gramática con atributos.
