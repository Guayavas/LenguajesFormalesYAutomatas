# Guía de Explicación: Analizador Sintáctico Recursivo (Punto 1)

Este documento proporciona una explicación detallada de la solución implementada para el Punto 1 del proyecto final. El objetivo es servir como guía para la presentación, explicando tanto la teoría de lenguajes formales aplicada como la implementación técnica en Python.

---

## 1. Estructura del Proyecto
El proyecto está organizado en la carpeta `PUNTO 1` con los siguientes archivos:

*   **`main.py`**: Punto de entrada. Contiene casos de prueba para validar el funcionamiento del analizador.
*   **`elemento.py`**: Define la clase `Elemento`, que representa un **Token**. Guarda el tipo (ej. 'i', '+', '&'), su valor real (si es un número) y su posición.
*   **`lexico.py`**: Gestiona la lista de tokens generados. Permite avanzar en la lectura y mostrar la cadena tokenizada.
*   **`no_terminal.py`**: Define la clase `NoTerminal`. Es la pieza clave para manejar **atributos**. Aquí se guardan los valores numéricos, lógicos y banderas de control.
*   **`parser_recursivo.py`**: El corazón del proyecto. Contiene el autómata léxico y la implementación de las 33 reglas de la gramática mediante funciones recursivas.

---

## 2. Análisis Léxico: Transformando el Texto en Tokens
Antes de que el Parser pueda aplicar las reglas gramaticales, la cadena de texto cruda (ej. `3.5 + 2`) debe ser procesada por el **Analizador Léxico**.

### ¿Cómo funciona en el código?
En `parser_recursivo.py`, el método principal es `analisis_lexico()`. Este recorre la cadena carácter por carácter y realiza lo siguiente:
1.  **Limpieza**: Elimina espacios en blanco y asegura que la cadena termine con el símbolo de fin de cadena `¬`.
2.  **Identificación**: Si encuentra un dígito, comienza a agrupar todos los caracteres que forman parte de ese número.
3.  **Clasificación**:
    *   Si es un número, crea un objeto `Elemento` (token) de tipo **'i'** y guarda su valor flotante.
    *   Si es un símbolo (`+`, `*`, `&`, etc.), crea un `Elemento` de ese tipo.

### El Autómata de Números (Validación)
Para que el sistema acepte números decimales correctamente, implementamos un **Autómata de Estados Finitos** en la función `determinar_numero(numero)`. Este autómata garantiza que el número esté bien formado (ej. que no haya dos puntos decimales como `3.5.2`).

**Estados del Autómata:**
*   **Estado 1 (Inicio)**: Esperando el primer dígito.
*   **Estado 2 (Entero)**: Se han leído uno o más dígitos. Si la cadena termina aquí, es un entero válido (ej. `500`).
*   **Estado 3 (Punto)**: Se leyó un punto decimal. Es un estado transitorio; no puede terminar aquí (ej. `3.` es inválido).
*   **Estado 4 (Decimal)**: Se leyó al menos un dígito después del punto. Es un estado final válido (ej. `3.14`).

**Fragmento de código clave en `parser_recursivo.py`:**
```python
while i < len(numero) and valido:
    simbolo = numero[i]
    match simbolo:
        case "0" | "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9":
            if estado == 1: estado = 2
            elif estado == 3: estado = 4
            # ... sigue procesando ...
        case ".":
            if estado == 2: estado = 3
            else: valido = False # Error: punto en lugar equivocado
```
Este rigor asegura que el Parser solo reciba datos "limpios" y bien formados.

---

## 3. Atributos: Entendiendo lo Heredado y Sintetizado
Esta es la parte fundamental que permite que el analizador no solo "valide" la cadena, sino que "calcule" su resultado. En la teoría de compiladores, usamos objetos `NoTerminal` (definidos en `no_terminal.py`) para transportar información por el árbol de derivación.

### ¿Qué contiene un `NoTerminal`?
Cada objeto de la clase `NoTerminal` actúa como un contenedor de atributos:
*   `valor`: Almacena el resultado numérico (ej. `15.0`).
*   `valor_logico`: Almacena el resultado booleano (`True` o `False`).
*   `relacional`: Una bandera (boolean) que indica si ese valor es el resultado de una comparación. Es vital para saber si podemos usar un operador `&` o `|`.

### Atributos Sintetizados (Hacia Arriba)
Un atributo es **sintetizado** cuando su valor se calcula a partir de sus hijos.
*   **Ejemplo en el código (`proc_f`)**:
    ```python
    def proc_f(self, s1):
        if self.sim == "i":
            # El valor 'sube' del token 'i' hacia el NoTerminal s1
            s1.set_valor_numero(self.lex1.dar_elemento(self.indice).dar_valor())
            self.avance()
    ```
    Aquí, `s1` es un atributo sintetizado porque recibe el valor directamente de un token (una hoja del árbol).

### Atributos Heredados (Hacia el Lado/Abajo)
Un atributo es **heredado** cuando un NoTerminal recibe un valor de su padre o de un hermano a la izquierda. Se usa principalmente para manejar la asociatividad a la izquierda en gramáticas que han sido transformadas para eliminar la recursión izquierda.

*   **Ejemplo en el código (`proc_e` y `proc_el`)**:
    ```python
    def proc_e(self, s1):
        s2 = NoTerminal("s2")
        self.proc_t(s2)       # T calcula un valor y lo guarda en s2 (Sintetizado)
        self.proc_el(s2, s1)  # Le PASAMOS s2 a E-L para que lo use. (Heredado)

    def proc_el(self, i1, s1):
        # i1 es el valor HEREDADO. Si hay una suma, lo usamos:
        if self.sim == "+":
            self.avance()
            s2 = NoTerminal("s2")
            self.proc_t(s2)
            s3 = NoTerminal("s3")
            self.suma(i1, s2, s3) # Sumamos el heredado (i1) con el nuevo (s2)
            self.proc_el(s3, s1)  # Pasamos el nuevo acumulado (s3) a la derecha
    ```
En resumen:
1. Los valores nacen en los números (`proc_f`).
2. Se "sintetizan" hacia las operaciones básicas.
3. Se "heredan" a través de las funciones `_L` (como `EL_L`, `T_L`, `P_L`) para ir acumulando los resultados de izquierda a derecha.

---

## 4. La Gramática y la Precedencia: El Mapa del Parser
La gramática de 33 reglas (detallada en `Gramatica Punto 1 corregida.md`) es el plano sobre el cual se construyó `parser_recursivo.py`. Cada función en el código corresponde a un símbolo no terminal de la gramática.

### La Jerarquía de Operaciones
La estructura de la gramática garantiza que las operaciones se resuelvan en el orden correcto (Precedencia). Las funciones que están más "abajo" en el árbol de llamadas (más cerca de los números) tienen mayor prioridad.

| Nivel | Símbolo | Operación | Función en Python | Prioridad |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `ELO` | OR (`\|`) | `proc_elo` | Mínima |
| 2 | `EL2` | AND (`&`) | `proc_el2` | |
| 3 | `ER` | Relacionales (`<, >, ==, !=`) | `proc_er` | |
| 4 | `E` | Suma y Resta (`+, -`) | `proc_e` | |
| 5 | `T` | Multiplicación y División (`*, /`) | `proc_t` | |
| 6 | `P` | Potenciación (`^`) | `proc_p` | |
| 7 | `F` | Números y Paréntesis | `proc_f` | Máxima |

### ¿Cómo se lee el código respecto a la gramática?
Si miras la regla #1 de la gramática: `<S> -> <ELO> {resultado}`, verás que en Python es:
```python
def proc_s(self):
    if self.sim in ["i", "("]:
        s1 = NoTerminal("s1")
        self.proc_elo(s1)  # Llama al siguiente nivel
        self.resultado(s1) # Acción semántica final
```
Este patrón se repite en las 33 reglas. Si la gramática dice que un no terminal puede ser vacío (`ε`), en el código lo manejamos con el caso `case _:` o verificando los símbolos de **Selección** (los símbolos que nos dicen qué camino tomar).

**Dato importante para la presentación:** La gramática es **LL(1)**. Esto significa que el parser solo necesita mirar **un símbolo adelante** (`self.sim`) para decidir qué función llamar sin equivocarse.

---

## 5. Acciones Semánticas: El Cerebro del Analizador
Las **acciones semánticas** son fragmentos de código que se ejecutan cuando el parser reconoce una estructura gramatical completa. En nuestro código, estas acciones están agrupadas al final de `parser_recursivo.py`.

### El Guardián: `validar_numerico` y `p_relacional`
Para evitar errores como sumar un número con un booleano (`5 + True`), creamos validadores:
*   **`validar_numerico(a, b, accion)`**: Antes de hacer `suma`, `mul` o `exp`, esta función revisa que `a` y `b` tengan la bandera `relacional = False`. Si alguno es un booleano, lanza un error de sintaxis.
*   **`p_relacional(i1, i2, operador)`**: Se usa en los operadores lógicos `&` y `|`. Exige que `i1` e `i2` tengan la bandera `relacional = True`.
    *   *Por esto `5 & 6` falla*: `5` y `6` son números (relacional=False).
    *   *Por esto `5>3 & 2<4` funciona*: Las comparaciones activan la bandera relacional.

### El Comparador Maestro: `p_comparar`
Esta función es la que maneja todos los símbolos relacionales (`<`, `>`, `<=`, `>=`, `==`, `!=`). Recibe un código numérico que identifica al operador:
1. `<=` | 2. `<` | 3. `>=` | 4. `>` | 5. `==` | 6. `!=`

```python
def p_comparar(self, i1, i3, i4, s4):
    codigo = int(i4.valor)
    if codigo == 1: resultado = i1.valor <= i3.valor
    elif codigo == 2: resultado = i1.valor < i3.valor
    # ... etc ...
    s4.set_valor_logico(resultado) # Esto pone relacional = True
```

### Operaciones Aritméticas
Funciones como `suma`, `resta`, `mul`, `div` y `exp` realizan el cálculo matemático real y guardan el resultado en un nuevo `NoTerminal` sintetizado. Todas incluyen un mensaje de `print` para que puedas ver en la consola cómo se va resolviendo la expresión paso a paso.

---

## 6. Trazado de un Ejemplo: ¿Qué pasa cuando ejecuto `(10 + 5) > 20`?

Para entender el flujo completo entre archivos y funciones, sigamos esta expresión:

1.  **Entrada**: El usuario escribe `(10 + 5) > 20` en `main.py`.
2.  **Léxico (`lexico.py`)**:
    *   El texto se convierte en tokens: `(`, `i (valor 10)`, `+`, `i (valor 5)`, `)`, `>`, `i (valor 20)`, `¬`.
3.  **Inicio del Parser (`parser_recursivo.py`)**:
    *   `proc_s()` llama a `proc_elo()`. Como no hay `|` ni `&`, bajamos rápidamente hasta `proc_er()`.
4.  **Procesando el Paréntesis**:
    *   `proc_er()` llama a `proc_e()` (aritmética).
    *   Dentro de `proc_e`, se llega a `proc_f()` que reconoce el `(`.
    *   Se reinicia el ciclo para lo que está dentro: `10 + 5`.
    *   `suma()` se activa: `10 + 5 = 15`. Este valor se guarda en un `NoTerminal`.
5.  **La Comparación**:
    *   Al salir del paréntesis, volvemos a `proc_erl()` (la parte derecha de la relación).
    *   Reconoce el símbolo `>`. Llama a `proc_ma()` que devuelve el código `4`.
    *   Procesa el `20`.
    *   Se llama a `p_comparar(15, 20, código 4, s4)`.
    *   **Cálculo**: ¿15 > 20? -> `False`.
    *   `s4` guarda `valor_logico = False` y `relacional = True`.
6.  **Fin**:
    *   El valor sube hasta `proc_s()`, que imprime: **"Resultado = False"**.

---

## 7. Casos de Error Comunes (Para explicar por qué fallan)

| Expresión | Por qué falla |
| :--- | :--- |
| `5 > 10 > 2` | **Error de Gramática**: La regla `ER_L` solo permite una comparación. Para esto se debe usar `5>10 & 10>2`. |
| `(5+2) & True` | **Error Semántico**: `&` exige que ambos lados sean relacionales. `(5+2)` da un número, no un booleano. |
| `10 / 0` | **Error en Acción Semántica**: La función `div` tiene un control explícito: `if i2.valor == 0: self.rechace(...)`. |
| `3.5.2 + 1` | **Error Léxico**: El autómata de números se detiene y marca "Número inválido" al encontrar el segundo punto. |

---

## Conclusión para la Presentación
Al explicar, recuerda decir: *"Implementamos un parser descendente recursivo donde cada función representa una regla de la gramática. El manejo de estados y atributos asegura que la precedencia se respete y que las validaciones lógicas impidan operaciones inválidas entre números y booleanos."*
