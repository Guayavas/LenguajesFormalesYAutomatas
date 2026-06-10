# DEFINICIÓN DE ATRIBUTOS

Para obtener el resultado numérico de la expresión, la expresión infija, la expresión postfija y la expresión prefija, se manejarán cuatro tipos de información:

* $v =$ valor numérico.
* $inf =$ expresión infija.
* $post =$ expresión postfija.
* $pre =$ expresión prefija.

En la gramática se usará la siguiente convención:
* $i1, i2, i3, \dots$ representan atributos heredados.
* $s1, s2, s3, \dots$ representan atributos sintetizados.

Cada atributo $i1, i2, s1, s2$, etc., representa la información necesaria de una subexpresión:
* $v$
* $inf$
* $post$
* $pre$

Es decir, cuando se diga que un atributo recibe una expresión, se entiende que recibe su valor numérico, su forma infija, su forma postfija y su forma prefija.

* Los atributos heredados sirven para llevar hacia la derecha el resultado acumulado.
* Los atributos sintetizados sirven para devolver hacia arriba el resultado calculado por un no terminal.

## ATRIBUTOS POR NO TERMINAL

### Para el no terminal [S]:
No maneja atributos propios, porque solo inicia el análisis y ejecuta el símbolo de acción `{respuesta}`.

### Para el no terminal [E]:
`[E]` maneja un atributo sintetizado $s1$.  
$s1$ recibe el resultado completo de una expresión aritmética, es decir:
* $s1.v$
* $s1.inf$
* $s1.post$
* $s1.pre$

### Para el no terminal [E-L]:
`[E-L]` maneja dos atributos:
* $i1 =$ atributo heredado que recibe el resultado acumulado de las sumas o restas anteriores.
* $s1 =$ atributo sintetizado que devuelve el resultado final de la secuencia de sumas o restas.

### Para el no terminal [T]:
`[T]` maneja un atributo sintetizado $s1$.  
$s1$ recibe el resultado completo de un término, es decir:
* $s1.v$
* $s1.inf$
* $s1.post$
* $s1.pre$

### Para el no terminal [T-L]:
`[T-L]` maneja dos atributos:
* $i1 =$ atributo heredado que recibe el resultado acumulado de las multiplicaciones o divisiones anteriores.
* $s1 =$ atributo sintetizado que devuelve el resultado final de la secuencia de multiplicaciones o divisiones.

### Para el no terminal [P]:
`[P]` maneja un atributo sintetizado $s1$.  
$s1$ recibe el resultado completo de una potencia, es decir:
* $s1.v$
* $s1.inf$
* $s1.post$
* $s1.pre$

### Para el no terminal [P-L]:
`[P-L]` maneja dos atributos:
* $i1 =$ atributo heredado que recibe la base acumulada de la potencia.
* $s1 =$ atributo sintetizado que devuelve el resultado final de la potencia.

### Para el no terminal [F]:
`[F]` maneja un atributo sintetizado $s1$.  
$s1$ recibe el resultado completo de un número o de una expresión entre paréntesis.

---

## DEFINICIÓN DE LOS SÍMBOLOS DE ACCIÓN

### `{respuesta}` $i1$
Muestra o guarda el resultado final de la expresión:
* $i1.v$
* $i1.inf$
* $i1.post$
* $i1.pre$

### `{suma}` $i1, i2, s1$
* $i1 =$ primer operando.
* $i2 =$ segundo operando.
* $s1 =$ resultado de la suma.

$$\begin{aligned}
s1.v &\leftarrow i1.v + i2.v \\
s1.inf &\leftarrow "(" + i1.inf + "+" + i2.inf + ")" \\
s1.post &\leftarrow i1.post + " " + i2.post + " +" \\
s1.pre &\leftarrow "+" + i1.pre + " " + i2.pre
\end{aligned}$$

### `{resta}` $i1, i2, s1$
* $i1 =$ primer operando.
* $i2 =$ segundo operando.
* $s1 =$ resultado de la resta.

$$\begin{aligned}
s1.v &\leftarrow i1.v - i2.v \\
s1.inf &\leftarrow "(" + i1.inf + "-" + i2.inf + ")" \\
s1.post &\leftarrow i1.post + " " + i2.post + " -" \\
s1.pre &\leftarrow "-" + i1.pre + " " + i2.pre
\end{aligned}$$

### `{mul}` $i1, i2, s1$
* $i1 =$ primer operando.
* $i2 =$ segundo operando.
* $s1 =$ resultado de la multiplicación.

$$\begin{aligned}
s1.v &\leftarrow i1.v \times i2.v \\
s1.inf &\leftarrow "(" + i1.inf + "*" + i2.inf + ")" \\
s1.post &\leftarrow i1.post + " " + i2.post + " *" \\
s1.pre &\leftarrow "*" + i1.pre + " " + i2.pre
\end{aligned}$$

### `{div}` $i1, i2, s1$
* $i1 =$ primer operando.
* $i2 =$ segundo operando.
* $s1 =$ resultado de la división.

$$\begin{aligned}
s1.v &\leftarrow i1.v / i2.v \\
s1.inf &\leftarrow "(" + i1.inf + "/" + i2.inf + ")" \\
s1.post &\leftarrow i1.post + " " + i2.post + " /" \\
s1.pre &\leftarrow "/" + i1.pre + " " + i2.pre
\end{aligned}$$

### `{exp}` $i1, i2, s1$
* $i1 =$ base de la potencia.
* $i2 =$ exponente de la potencia.
* $s1 =$ resultado de la potencia.

$$\begin{aligned}
s1.v &\leftarrow i1.v \wedge i2.v \\
s1.inf &\leftarrow "(" + i1.inf + "\wedge" + i2.inf + ")" \\
s1.post &\leftarrow i1.post + " " + i2.post + " \wedge" \\
s1.pre &\leftarrow "\wedge" + i1.pre + " " + i2.pre
\end{aligned}$$

*Nota: el símbolo $\wedge$ representa potencia.*

---

## GRAMÁTICA CON ATRIBUTOS Y SÍMBOLOS DE ACCIÓN

### $[S] \rightarrow [E]\ s1\ \{respuesta\}\ i1$
* **Reglas de copia:**
  $$i1 \leftarrow s1$$
* **Interpretación:**
  El no terminal `[E]` calcula la expresión completa y la deja en $s1$. Luego $i1$ recibe ese resultado para que el símbolo de acción `{respuesta}` lo muestre.

### $[E]\ s1 \rightarrow [T]\ s2\ [E-L]\ i1, s3$
* **Reglas de copia:**
  $$\begin{aligned}
  i1 &\leftarrow s2 \\
  s1 &\leftarrow s3
  \end{aligned}$$
* **Interpretación:**
  El no terminal `[T]` calcula el primer término y lo deja en $s2$. El atributo $i1$ lleva ese resultado hacia `[E-L]`. El no terminal `[E-L]` devuelve el resultado final en $s3$. El atributo $s1$ devuelve el resultado final de `[E]`.

### $[E-L]\ i1, s1 \rightarrow +\ [T]\ s2\ \{suma\}\ i2, i3, s3\ [E-L]\ i4, s4$
* **Reglas de copia:**
  $$\begin{aligned}
  i2 &\leftarrow i1 \\
  i3 &\leftarrow s2 \\
  i4 &\leftarrow s3 \\
  s1 &\leftarrow s4
  \end{aligned}$$
* **Regla del símbolo de acción:**
  $$\{suma\}: s3 \leftarrow suma(i2, i3)$$
* **Interpretación:**
  El atributo $i1$ trae el resultado acumulado antes del operador $+$. El no terminal `[T]` calcula el nuevo término y lo deja en $s2$. El atributo $i2$ lleva el primer operando hacia `{suma}`. El atributo $i3$ lleva el segundo operando hacia `{suma}`. El atributo $s3$ recibe el resultado de la suma. El atributo $i4$ lleva ese resultado hacia el siguiente `[E-L]`. El atributo $s4$ recibe el resultado final del siguiente `[E-L]`. El atributo $s1$ devuelve el resultado final de esta producción.

### $[E-L]\ i1, s1 \rightarrow -\ [T]\ s2\ \{resta\}\ i2, i3, s3\ [E-L]\ i4, s4$
* **Reglas de copia:**
  $$\begin{aligned}
  i2 &\leftarrow i1 \\
  i3 &\leftarrow s2 \\
  i4 &\leftarrow s3 \\
  s1 &\leftarrow s4
  \end{aligned}$$
* **Regla del símbolo de acción:**
  $$\{resta\}: s3 \leftarrow resta(i2, i3)$$
* **Interpretación:**
  El atributo $i1$ trae el resultado acumulado antes del operador $-$. El no terminal `[T]` calcula el nuevo término y lo deja en $s2$. El atributo $i2$ lleva el primer operando hacia `{resta}`. El atributo $i3$ lleva el segundo operando hacia `{resta}`. El atributo $s3$ recibe el resultado de la resta. El atributo $i4$ lleva ese resultado hacia el siguiente `[E-L]`. El atributo $s4$ recibe el resultado final del siguiente `[E-L]`. El atributo $s1$ devuelve el resultado final de esta producción.

### $[E-L]\ i1, s1 \rightarrow e$
* **Reglas de copia:**
  $$s1 \leftarrow i1$$
* **Interpretación:**
  Si no hay más operadores $+$ o $-$, el resultado acumulado en $i1$ se copia hacia $s1$.

### $[T]\ s1 \rightarrow [P]\ s2\ [T-L]\ i1, s3$
* **Reglas de copia:**
  $$\begin{aligned}
  i1 &\leftarrow s2 \\
  s1 &\leftarrow s3
  \end{aligned}$$
* **Interpretación:**
  El no terminal `[P]` calcula la primera potencia y la deja en $s2$. El atributo $i1$ lleva ese resultado hacia `[T-L]`. El no terminal `[T-L]` devuelve el resultado final en $s3$. El atributo $s1$ devuelve el resultado final de `[T]`.

### $[T-L]\ i1, s1 \rightarrow *\ [P]\ s2\ \{mul\}\ i2, i3, s3\ [T-L]\ i4, s4$
* **Reglas de copia:**
  $$\begin{aligned}
  i2 &\leftarrow i1 \\
  i3 &\leftarrow s2 \\
  i4 &\leftarrow s3 \\
  s1 &\leftarrow s4
  \end{aligned}$$
* **Regla del símbolo de acción:**
  $$\{mul\}: s3 \leftarrow mul(i2, i3)$$
* **Interpretación:**
  El atributo $i1$ trae el resultado acumulado antes del operador $*$. El no terminal `[P]` calcula la nueva potencia y la deja en $s2$. El atributo $i2$ lleva el primer operando hacia `{mul}`. El atributo $i3$ lleva el segundo operando hacia `{mul}`. El atributo $s3$ recibe el resultado de la multiplicación. El atributo $i4$ lleva ese resultado hacia el siguiente `[T-L]`. El atributo $s4$ recibe el resultado final del siguiente `[T-L]`. El atributo $s1$ devuelve el resultado final de esta producción.

### $[T-L]\ i1, s1 \rightarrow /\ [P]\ s2\ \{div\}\ i2, i3, s3\ [T-L]\ i4, s4$
* **Reglas de copia:**
  $$\begin{aligned}
  i2 &\leftarrow i1 \\
  i3 &\leftarrow s2 \\
  i4 &\leftarrow s3 \\
  s1 &\leftarrow s4
  \end{aligned}$$
* **Regla del símbolo de acción:**
  $$\{div\}: s3 \leftarrow div(i2, i3)$$
* **Interpretación:**
  El atributo $i1$ trae el resultado acumulado antes del operador $/$. El no terminal `[P]` calcula la nueva potencia y la deja en $s2$. El atributo $i2$ lleva el primer operando hacia `{div}`. El atributo $i3$ lleva el segundo operando hacia `{div}`. El atributo $s3$ recibe el resultado de la división. El atributo $i4$ lleva ese resultado hacia el siguiente `[T-L]`. El atributo $s4$ recibe el resultado final del siguiente `[T-L]`. El atributo $s1$ devuelve el resultado final de esta producción.

### $[T-L]\ i1, s1 \rightarrow e$
* **Reglas de copia:**
  $$s1 \leftarrow i1$$
* **Interpretación:**
  Si no hay más operadores $*$ o $/$, el resultado acumulado en $i1$ se copia hacia $s1$.

### $[P]\ s1 \rightarrow [F]\ s2\ [P-L]\ i1, s3$
* **Reglas de copia:**
  $$\begin{aligned}
  i1 &\leftarrow s2 \\
  s1 &\leftarrow s3
  \end{aligned}$$
* **Interpretación:**
  El no terminal `[F]` calcula el factor y lo deja en $s2$. El atributo $i1$ lleva ese resultado hacia `[P-L]`. El no terminal `[P-L]` devuelve el resultado final en $s3$. El atributo $s1$ devuelve el resultado final de `[P]`.

### $[P-L]\ i1, s1 \rightarrow \ \wedge\ [F]\ s2\ \{exp\}\ i2, i3, s3\ [P-L]\ i4, s4$
* **Reglas de copia:**
  $$\begin{aligned}
  i2 &\leftarrow i1 \\
  i3 &\leftarrow s2 \\
  i4 &\leftarrow s3 \\
  s1 &\leftarrow s4
  \end{aligned}$$
* **Regla del símbolo de acción:**
  $$\{exp\}: s3 \leftarrow exp(i2, i3)$$
* **Interpretación:**
  El atributo $i1$ trae la base acumulada. El no terminal `[F]` calcula el exponente y lo deja en $s2$. El atributo $i2$ lleva la base hacia `{exp}`. El atributo $i3$ lleva el exponente hacia `{exp}`. El atributo $s3$ recibe el resultado de la potencia. El atributo $i4$ lleva ese resultado hacia el siguiente `[P-L]`. El atributo $s4$ recibe el resultado final. En esta implementación, la potencia es asociativa por la izquierda.
  *Ejemplo: $2\wedge3\wedge2$ se interpreta como $(2\wedge3)\wedge2$.*

### $[P-L]\ i1, s1 \rightarrow e$
* **Reglas de copia:**
  $$s1 \leftarrow i1$$
* **Interpretación:**
  Si no hay operador $\wedge$, el resultado acumulado en $i1$ se copia hacia $s1$.

### $[F]\ s1 \rightarrow (\ [E]\ s2\ )$
* **Reglas de copia:**
  $$s1 \leftarrow s2$$
* **Interpretación:**
  El no terminal `[E]` calcula la expresión que está dentro de los paréntesis y la deja en $s2$. El atributo $s1$ devuelve ese mismo resultado hacia `[F]`.

### $[F]\ s1 \rightarrow I$
* **Reglas de copia:**
  $$\begin{aligned}
  s1.v &\leftarrow \text{valor del token } I \\
  s1.inf &\leftarrow \text{lexema del token } I \\
  s1.post &\leftarrow \text{lexema del token } I \\
  s1.pre &\leftarrow \text{lexema del token } I
  \end{aligned}$$
* **Interpretación:**
  El token $I$ representa un número reconocido por el analizador léxico. Ese número inicia las cuatro representaciones de la expresión.

---

## TABLA DE ACCIÓN / CONTROL

| Tope de pila | I | ( | ) | + | - | * | / | $\wedge$ | \$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **[S]** | #1 | #1 | Error | Error | Error | Error | Error | Error | Error |
| **[E]** | #2 | #2 | Error | Error | Error | Error | Error | Error | Error |
| **[E-L]** | Error | Error | #5 | #3 | #4 | Error | Error | Error | #5 |
| **[T]** | #6 | #6 | Error | Error | Error | Error | Error | Error | Error |
| **[T-L]** | Error | Error | #9 | #9 | #9 | #7 | #8 | Error | #9 |
| **[P]** | #10 | #10 | Error | Error | Error | Error | Error | Error | Error |
| **[P-L]** | Error | Error | #12 | #12 | #12 | #12 | #12 | #11 | #12 |
| **[F]** | #14 | #13 | Error | Error | Error | Error | Error | Error | Error |

---

## TABLA DE PRODUCCIONES SEGÚN EL NÚMERO DE LA TABLA DE CONTROL

| Número | Producción | Reglas de copia / acción semántica |
| :---: | :--- | :--- |
| **#1** | $[S] \rightarrow [E]\ s1\ \{respuesta\}\ i1$ | $i1 \leftarrow s1$ |
| **#2** | $[E]\ s1 \rightarrow [T]\ s2\ [E-L]\ i1, s3$ | $i1 \leftarrow s2$<br>$s1 \leftarrow s3$ |
| **#3** | $[E-L]\ i1, s1 \rightarrow +\ [T]\ s2\ \{suma\}\ i2, i3, s3\ [E-L]\ i4, s4$ | $i2 \leftarrow i1$<br>$i3 \leftarrow s2$<br>$i4 \leftarrow s3$<br>$s1 \leftarrow s4$<br>$\{suma\}: s3 \leftarrow suma(i2, i3)$ |
| **#4** | $[E-L]\ i1, s1 \rightarrow -\ [T]\ s2\ \{resta\}\ i2, i3, s3\ [E-L]\ i4, s4$ | $i2 \leftarrow i1$<br>$i3 \leftarrow s2$<br>$i4 \leftarrow s3$<br>$s1 \leftarrow s4$<br>$\{resta\}: s3 \leftarrow resta(i2, i3)$ |
| **#5** | $[E-L]\ i1, s1 \rightarrow e$ | $s1 \leftarrow i1$ |
| **#6** | $[T]\ s1 \rightarrow [P]\ s2\ [T-L]\ i1, s3$ | $i1 \leftarrow s2$<br>$s1 \leftarrow s3$ |
| **#7** | $[T-L]\ i1, s1 \rightarrow *\ [P]\ s2\ \{mul\}\ i2, i3, s3\ [T-L]\ i4, s4$ | $i2 \leftarrow i1$<br>$i3 \leftarrow s2$<br>$i4 \leftarrow s3$<br>$s1 \leftarrow s4$<br>$\{mul\}: s3 \leftarrow mul(i2, i3)$ |
| **#8** | $[T-L]\ i1, s1 \rightarrow /\ [P]\ s2\ \{div\}\ i2, i3, s3\ [T-L]\ i4, s4$ | $i2 \leftarrow i1$<br>$i3 \leftarrow s2$<br>$i4 \leftarrow s3$<br>$s1 \leftarrow s4$<br>$\{div\}: s3 \leftarrow div(i2, i3)$ |
| **#9** | $[T-L]\ i1, s1 \rightarrow e$ | $s1 \leftarrow i1$ |
| **#10** | $[P]\ s1 \rightarrow [F]\ s2\ [P-L]\ i1, s3$ | $i1 \leftarrow s2$<br>$s1 \leftarrow s3$ |
| **#11** | $[P-L]\ i1, s1 \rightarrow \ \wedge\ [F]\ s2\ \{exp\}\ i2, i3, s3\ [P-L]\ i4, s4$ | $i2 \leftarrow i1$<br>$i3 \leftarrow s2$<br>$i4 \leftarrow s3$<br>$s1 \leftarrow s4$<br>$\{exp\}: s3 \leftarrow exp(i2, i3)$ |
| **#12** | $[P-L]\ i1, s1 \rightarrow e$ | $s1 \leftarrow i1$ |
| **#13** | $[F]\ s1 \rightarrow (\ [E]\ s2\ )$ | $s1 \leftarrow s2$ |
| **#14** | $[F]\ s1 \rightarrow I$ | $s1.v \leftarrow \text{valor del token } I$<br>$s1.inf \leftarrow \text{lexema del token } I$<br>$s1.post \leftarrow \text{lexema del token } I$<br>$s1.pre \leftarrow \text{lexema del token } I$ |

---

## TABLA PARA SÍMBOLOS DE ACCIÓN

| Tope de pila | Acción |
| :--- | :--- |
| **{respuesta}** | Ejecutar `{respuesta}`, Pop, Retiene |
| **{suma}** | Ejecutar `{suma}`, Pop, Retiene |
| **{resta}** | Ejecutar `{resta}`, Pop, Retiene |
| **{mul}** | Ejecutar `{mul}`, Pop, Retiene |
| **{div}** | Ejecutar `{div}`, Pop, Retiene |
| **{exp}** | Ejecutar `{exp}`, Pop, Retiene |

---

## DETALLE DE LOS SÍMBOLOS DE ACCIÓN

| Símbolo de acción | Entrada | Salida | Reglas semánticas |
| :--- | :--- | :--- | :--- |
| **{respuesta}** | $i1$ | Muestra el resultado final | Mostrar $i1.v$<br>Mostrar $i1.inf$<br>Mostrar $i1.post$<br>Mostrar $i1.pre$ |
| **{suma}** | $i1, i2$ | $s1$ | $s1.v \leftarrow i1.v + i2.v$<br>$s1.inf \leftarrow "(" + i1.inf + "+" + i2.inf + ")"$<br>$s1.post \leftarrow i1.post + " " + i2.post + " +"$<br>$s1.pre \leftarrow "+" + i1.pre + " " + i2.pre$ |
| **{resta}** | $i1, i2$ | $s1$ | $s1.v \leftarrow i1.v - i2.v$<br>$s1.inf \leftarrow "(" + i1.inf + "-" + i2.inf + ")"$<br>$s1.post \leftarrow i1.post + " " + i2.post + " -"$<br>$s1.pre \leftarrow "-" + i1.pre + " " + i2.pre$ |
| **{mul}** | $i1, i2$ | $s1$ | $s1.v \leftarrow i1.v \times i2.v$<br>$s1.inf \leftarrow "(" + i1.inf + "*" + i2.inf + ")"$<br>$s1.post \leftarrow i1.post + " " + i2.post + " *"$<br>$s1.pre \leftarrow "*" + i1.pre + " " + i2.pre$ |
| **{div}** | $i1, i2$ | $s1$ | $s1.v \leftarrow i1.v / i2.v$<br>$s1.inf \leftarrow "(" + i1.inf + "/" + i2.inf + ")"$<br>$s1.post \leftarrow i1.post + " " + i2.post + " /"$<br>$s1.pre \leftarrow "/" + i1.pre + " " + i2.pre$ |
| **{exp}** | $i1, i2$ | $s1$ | $s1.v \leftarrow i1.v \wedge i2.v$<br>$s1.inf \leftarrow "(" + i1.inf + "\wedge" + i2.inf + ")"$<br>$s1.post \leftarrow i1.post + " " + i2.post + " \wedge"$<br>$s1.pre \leftarrow "\wedge" + i1.pre + " " + i2.pre$ |