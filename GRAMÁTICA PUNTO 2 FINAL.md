# Especificación de la Gramática Atribuida para Expresiones Aritméticas

## DEFINICIÓN DE ATRIBUTOS
Para obtener el resultado numérico de la expresión, la expresión infija, la expresión postfija y la expresión prefija, se manejarán cuatro tipos de información:
* **v:** valor numérico.
* **inf:** expresión infija.
* **post:** expresión postfija.
* **pre:** expresión prefija.

En la gramática se usará la siguiente convención:
* `i1, i2, i3, ...` representan atributos **heredados**.
* `s1, s2, s3, ...` representan atributos **sintetizados**.

Cada atributo `i1`, `i2`, `s1`, `s2`, etc., representa la información necesaria de una subexpresión (`v`, `inf`, `post`, `pre`). Es decir, cuando se diga que un atributo recibe una expresión, se entiende que recibe su valor numérico, su forma infija, su forma postfija y su forma prefija.

* **Los atributos heredados** sirven para llevar hacia la derecha el resultado acumulado.
* **Los atributos sintetizados** sirven para devolver hacia arriba el resultado calculado por un no terminal.

---

## ATRIBUTOS POR NO TERMINAL

### Para el no terminal `[S]`
No maneja atributos propios, porque solo inicia el análisis y ejecuta el símbolo de acción `{respuesta}`.

### Para el no terminal `[E]`
* `[E]` maneja un atributo sintetizado `s1`.
* `s1` recibe el resultado completo de una expresión aritmética: `s1.v`, `s1.inf`, `s1.post`, `s1.pre`.

### Para el no terminal `[E-L]`
* `[E-L]` maneja dos atributos:
  * `i1`: atributo heredado que recibe el resultado acumulado de las sumas o restas anteriores.
  * `s1`: atributo sintetizado que devuelve el resultado final de la secuencia de sumas o restas.

### Para el no terminal `[T]`
* `[T]` maneja un atributo sintetizado `s1`.
* `s1` recibe el resultado completo de un término: `s1.v`, `s1.inf`, `s1.post`, `s1.pre`.

### Para el no terminal `[T-L]`
* `[T-L]` maneja dos atributos:
  * `i1`: atributo heredado que recibe el resultado acumulado de las multiplicaciones o divisiones anteriores.
  * `s1`: atributo sintetizado que devuelve el resultado final de la secuencia de multiplicaciones o divisiones.

### Para el no terminal `[P]`
* `[P]` maneja un atributo sintetizado `s1`.
* `s1` recibe el resultado completo de una potencia: `s1.v`, `s1.inf`, `s1.post`, `s1.pre`.

### Para el no terminal `[P-L]`
* `[P-L]` maneja dos atributos:
  * `i1`: atributo heredado que recibe la base acumulada de la potencia.
  * `s1`: atributo sintetizado que devuelve el resultado final de la potencia.

### Para el no terminal `[F]`
* `[F]` maneja un atributo sintetizado `s1`.
* `s1` recibe el resultado completo de un número o de una expresión entre paréntesis.

---

## DEFINICIÓN DE LOS SÍMBOLOS DE ACCIÓN

### `{respuesta} i1`
Muestra o guarda el resultado final de la expresión: `i1.v`, `i1.inf`, `i1.post`, `i1.pre`.

### `{suma} i1, i2, s1`
* `i1` = primer operando.
* `i2` = segundo operando.
* `s1` = resultado de la suma.
* **Asignaciones:**
  ```text
  s1.v    <-- i1.v + i2.v
  s1.inf  <-- "(" + i1.inf + "+" + i2.inf + ")"
  s1.post <-- i1.post + " " + i2.post + " +"
  s1.pre  <-- "+ " + i1.pre + " " + i2.pre