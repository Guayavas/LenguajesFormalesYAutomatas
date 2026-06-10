# PRÁCTICA No 1
## LENGUAJES FORMALES Y AUTÓMATAS
### NELSON JARAMILLO ENRÍQUEZ

Implementar un analizador sintáctico con procesamiento descendente en forma recursiva de una gramática que reconozca una expresión lógico aritmética que tiene los siguientes operandos:

**Lógicos**
AND y OR

**Relacionales**
<, >, >=, <=, ==, !=

**Aritméticos**
+, -, *, /, ^

La gramática que se va a ampliar para reconocer los operadores anteriores es la siguiente:
1. `<S>` → `<E>` {Respuesta}
2. `<E>` → `<T>` `<E-L>`
3. `<E-L>` → + `<T>` `<E-L>`
4. `<E-L>` → ε
5. `<T>` → `<P>` `<T-L>`
6. `<T-L>` → * `<P>` `<T-L>`
7. `<T-L>` → ε
8. `<P>` → (`<E>`)
9. `<P>` → I

Para introducir los operadores relacionales y lógicos se debe tener presente los siguientes conceptos:

1. **Niveles de precedencia.** Al igual que los operadores aritméticos, los operadores lógicos y relacionales, tienen niveles de precedencia, en donde los operadores relacionales, tienen mayor prioridad que los operadores lógicos y dentro de los lógicos el operador OR tiene menor prioridad que el AND.
2. Los operadores relacionales tienen igual prioridad pero no se admite dentro de la computación dos operadores relacionales consecutivos, debe estar mediado por un operador lógico.
   $6>10>50$ no es válido, esto se reemplaza por $6>10 \text{ and } 10>50$
3. Los operadores aritméticos tienen mayor prioridad que los operadores relacionales y lógicos.
4. La gramática que se va a implementar es la que se ha venido estudiando, la cual tiene los niveles de prioridad más bajos en las primeras producciones (+, -), por lo que, al incorporar los operadores relacionales y lógicos deben estar antes que los operadores aritméticos.
5. En la construcción de la gramática, primero debe tratarse el operador OR luego el operador AND, luego los relacionales y por último los aritméticos.
   * Incluir el operador NOT
   * Nivel de operador OR
   * Nivel de operador AND
   * Nivel de operadores relacionales
   * Nivel de operadores aritméticos
   * Nivel de paréntesis
6. Para los operadores OR y AND, se maneja el mismo concepto que se tiene para los aritméticos, es decir, tres producciones que lo soportan.

### Para trabajar el OR (|)
1. `<S>` → `<ELO>`
2. `<ELO>` → `<EL2>` `<ELO_L>`
3. `<ELO_L>` → | `<EL2>` `<ELO_L>`
4. `<ELO_L>` → ε

`<ELO_L>` permite que se puedan trabajar una lista de OR:
`5>2 | 20<50 | 10>30`

### Para trabajar el AND (&) se tiene las siguientes producciones
1. `<EL2>` → `<ER>` `<EL2_L>`
2. `<EL2_L>` → & `<ER>` `<EL2_L>`
3. `<EL2_L>` → ε

`<EL2_L>` permite que se puedan trabajar una lista de AND:
`5>2 & 20<50 & 10>30`

### Operadores Relacionales
`3>5 & 2>4`

Para los operadores relacionales se tienen en cuenta las siguientes producciones:
1. `<ER>` → `<E>` `<ER_L>`
2. `<ER_L>` → `<OR>` `<E>`
3. `<ER_L>` → ε
4. `<OR>` → <
5. `<OR>` → >
6. `<OR>` → ==
7. `<OR>` → !=
8. `<OR>` → <=
9. `<OR>` → >=

Para que los operadores relacionales garanticen gramática LL(1) se tiene que realizar factorización de las producciones de `<OR>` por lo que las producciones serían:
1. `<OR>` → < `<ME>`
2. `<ME>` → =
3. `<ME>` → ε
4. `<OR>` → > `<MA>`
5. `<MA>` → =
6. `<MA>` → ε
7. `<OR>` → = `<IG>`
8. `<IG>` → =
9. `<OR>` → ! `<DI>`
10. `<DI>` → =

En donde `<ER_L>`, no genera una lista de operadores relacionales.

### Entonces la gramática total queda:
1. `<S>` → `<ELO>`
2. `<ELO>` → `<EL2>` `<ELO_L>`
3. `<ELO_L>` → | `<EL2>` `<ELO_L>`
4. `<ELO_L>` → ε
5. `<EL2>` → `<ER>` `<EL2_L>`
6. `<EL2_L>` → & `<ER>` `<EL2_L>`
7. `<EL2_L>` → ε
8. `<ER>` → `<E>` `<ER_L>`
9. `<ER_L>` → `<OR>` `<E>`
10. `<ER_L>` → ε
11. `<OR>` → < `<ME>`
12. `<ME>` → =
13. `<ME>` → ε
14. `<OR>` → > `<MA>`
15. `<MA>` → =
16. `<MA>` → ε
17. `<OR>` → = `<IG>`
18. `<IG>` → =
19. `<OR>` → ! `<DI>`
20. `<DI>` → =
21. `<E>` → `<T>` `<E-L>`
22. `<E-L>` → + `<T>` `<E-L>`
23. `<E-L>` → - `<T>` `<E-L>`
24. `<E-L>` → ε
25. `<T>` → `<P>` `<T-L>`
26. `<T-L>` → * `<P>` `<T-L>`
27. `<T-L>` → / `<P>` `<T-L>`
28. `<T-L>` → ε
29. `<P>` → `<F>` `<P-L>`
30. `<P-L>` → ^ `<F>` `<P-L>`
31. `<P-L>` → ε
32. `<F>` → (`<ELO>`)
33. `<F>` → I

La gramática debe reconocer expresiones como:
`(25.5+30.2)+50` y entregar el resultado `105.5`
`((5.5/3)+10)>20 & 20.5<10` entregar el resultado de `False`

Si una expresión involucra un operador relacional o un lógico, el resultado debe ser True o False.
Si una expresión involucra solo operadores aritméticos, debe entregar un valor numérico.

---

### Conjunto de selección
1. `<S>` → `<ELO>` {RESPUESTA}
   selección(1) = { I, ( }
2. `<ELO>` → `<EL2>` `<ELO_L>`
   selección(2) = { I, ( }
3. `<ELO_L>` → | `<EL2>` `<ELO_L>`
   selección(3) = { | }
4. `<ELO_L>` → ε
   selección(4) = { ¢, ) }
5. `<EL2>` → `<ER>` `<EL2_L>`
   selección(5) = { I, ( }
6. `<EL2_L>` → & `<ER>` `<EL2_L>`
   selección(6) = { & }
7. `<EL2_L>` → ε
   selección(7) = { ¢, ), | }
8. `<ER>` → `<E>` `<ER_L>`
   selección(8) = { I, ( }
9. `<ER_L>` → `<OR>` `<E>`
   selección(9) = { <, >, =, ! }
10. `<ER_L>` → ε
    selección(10) = { ¢, ), &, | }
11. `<OR>` → < `<ME>`
    selección(11) = { < }
12. `<ME>` → =
    selección(12) = { = }
13. `<ME>` → ε
    selección(13) = { I, ( }
14. `<OR>` → > `<MA>`
    selección(14) = { > }
15. `<MA>` → =
    selección(15) = { = }
16. `<MA>` → ε
    selección(16) = { I, ( }
17. `<OR>` → = `<IG>`
    selección(17) = { = }
18. `<IG>` → =
    selección(18) = { = }
19. `<OR>` → ! `<DI>`
    selección(19) = { ! }
20. `<DI>` → =
    selección(20) = { = }
21. `<E>` → `<T>` `<E-L>`
    selección(21) = { I, ( }
22. `<E-L>` → + `<T>` `<E-L>`
    selección(22) = { + }
23. `<E-L>` → - `<T>` `<E-L>`
    selección(23) = { - }
24. `<E-L>` → ε
    selección(24) = { ¢, &, |, >, <, =, !, ) }
25. `<T>` → `<P>` `<T-L>`
    selección(25) = { I, ( }
26. `<T-L>` → * `<P>` `<T-L>`
    selección(26) = { * }
27. `<T-L>` → / `<P>` `<T-L>`
    selección(27) = { / }
28. `<T-L>` → ε
    selección(28) = { ¢, &, |, >, <, =, !, ), +, - }
29. `<P>` → `<F>` `<P-L>`
    selección(29) = { I, ( }
30. `<P-L>` → ^ `<F>` `<P-L>`
    selección(30) = { ^ }
31. `<P-L>` → ε
    selección(31) = { ¢, &, |, >, <, =, !, ), +, -, *, / }
32. `<F>` → (`<ELO>`)
    selección(32) = { ( }
33. `<F>` → I
    selección(33) = { I }

Para la anterior gramática las producciones 18 y 20 no son necesarias se las pudo haber dejado como:
17. `<OR>` → >=
19. `<OR>` → !=
selección(17) = { = }
selección(19) = { ! }
Pero la tabla está construida para la gramática completa.

---

### Tabla de control de la máquina de pila

| | I | + | - | * | / | ^ | < | > | = | ! | & | \| | ( | ) | ¢ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **S** | #1 | | | | | | | | | | | | #1 | | |
| **ELO** | #2 | | | | | | | | | | | | #2 | | |
| **EL2** | #5 | | | | | | | | | | | | #5 | | |
| **ELOL** | | | | | | | | | | | | #3 | | #4 | #4 |
| **EL2L** | | | | | | | | | | | #6 | #7 | | #7 | #7 |
| **ER** | #8 | | | | | | | | | | | | #8 | | |
| **ERL** | | | | | | | #9 | #9 | #9 | #9 | #10 | #10 | | #10 | #10 |
| **OR** | | | | | | | #11 | #14 | #17 | #19 | | | | | |
| **E** | #21 | | | | | | | | | | | | #21 | | |
| **ME** | #13 | | | | | | | | #12 | | | | #13 | | |
| **MA** | #16 | | | | | | | | #15 | | | | #16 | | |
| **IG** | | | | | | | | | #18 | | | | | | |
| **DI** | | | | | | | | | #20 | | | | | | |
| **E-L** | | #22 | #23 | | | | #24 | #24 | #24 | #24 | #24 | #24 | | #24 | #24 |
| **T** | #25 | | | | | | | | | | | | #25 | | |
| **T-L** | | #28 | #28 | #26 | #27 | | #28 | #28 | #28 | #28 | #28 | #28 | | #28 | #28 |
| **P** | #29 | | | | | | | | | | | | #29 | | |
| **P-L** | | #31 | #31 | #31 | #31 | #30 | #31 | #31 | #31 | #31 | #31 | #31 | | #31 | #31 |
| **F** | #33 | | | | | | | | | | | | #32 | | |
| **Zo** | | | | | | | | | | | | | | | Acepte |

* **{Resultado}**: Ejecute el Resultado, pop, retiene
* **{procOR}**: Ejecute el procOR, pop, retiene
* **{procAND}**: Ejecute el, pop, retiene
* **{pRelacional}**: Ejecute el Resultado, pop, retiene
* **{pComparar}**: Ejecute el Resultado, pop, retiene
* **{suma}**: Ejecute el Resultado, pop, retiene
* **{resta}**: Ejecute el Resultado, pop, retiene
* **{mul}**: Ejecute el Resultado, pop, retiene
* **{div}**: Ejecute el Resultado, pop, retiene
* **{exp}**: Ejecute el Resultado, pop, retiene

---

### Detalles de las Reglas (#)
* **#1**: reemplace({RESPUESTA}`<ELO>`), retiene
* **#2**: reemplace(`<ELO_L>` `<EL2>`), retiene
* **#3**: reemplace(`<ELO_L>` {procOR} {pRelacional} `<EL2>`), avance
* **#4**: pop, retiene
* **#5**: reemplace(`<EL2_L>` `<ER>`), retiene
* **#6**: reemplace(`<EL2_L>` {procAND} {pRelacional} `<ER>`), avance
* **#7**: pop, retiene
* **#8**: reemplace(`<ER_L>` `<E>`), retiene
* **#9**: reemplace({pComparar} `<E>` `<OR>`), retiene
* **#10**: pop, retiene
* **#11**: reemplace(`<ME>`), avance
* **#12**: pop, avance
* **#13**: pop, retiene
* **#14**: reemplace(`<MA>`), avance
* **#15**: pop, avance
* **#16**: pop, retiene
* **#17**: reemplace(`<IG>`), avance
* **#18**: pop, avance
* **#19**: reemplace(`<DI>`), avance
* **#20**: pop, avance
* **#21**: reemplace(`<E_L>` `<T>`), retiene
* **#22**: reemplace(`<E_L>` {suma} `<T>`), avance
* **#23**: reemplace(`<E_L>` {resta} `<T>`), avance
* **#24**: pop, retiene
* **#25**: reemplace(`<T_L>` `<P>`), retiene
* **#26**: reemplace(`<T_L>` {mul} `<P>`), avance
* **#27**: reemplace(`<T_L>` {div} `<P>`), avance
* **#28**: pop, retiene
* **#29**: reemplace(`<P_L>` `<F>`), retiene
* **#30**: reemplace(`<P_L>` {exp} `<F>`), avance
* **#31**: pop, retiene
* **#32**: reemplace((`<ELO>`), avance
* **#33**: pop, avance

---

### Gramática con atributos y en forma simple de asignación
`5&6` o `5/8` no debe permitirse. `5>6 & 3<4` sí es correcto.

1. `<S>` → `<ELO>` {resultado}
   $i1 \leftarrow s1$
2. `<ELO>` → `<EL2>` `<ELO_L>`
   $il \leftarrow s3$
3. `<ELO_L>` $il.s1$ → | `<EL2>` {pRelacional} {procOR} `<ELO_L>`
   $sl \leftarrow s3$, $il \leftarrow s2$, $s4 \leftarrow sl$, $sl \leftarrow s5$
4. `<ELO_L>` $il.s1$ → ε
   $sl \leftarrow il$
5. `<EL2>` → `<ER>` `<EL2_L>`
   $s1 \leftarrow s2$, $il \leftarrow s2$
6. `<EL2_L>` $il.s1$ → & `<ER>` {pRelacional} {procAND} `<EL2_L>`
   $sl \leftarrow s3$, $il \leftarrow s2$, $s4 \leftarrow sl$, $sl \leftarrow s5$
7. `<EL2_L>` $il.s1$ → ε
   $sl \leftarrow il$
8. `<ER>` → `<E>` `<ER_L>`
   $sl \leftarrow s3$, $il \leftarrow s2$
9. `<ER_L>` $il.s1$ → `<OR>` `<E>` {pComparar}
   $s1 \leftarrow i1$
10. `<ER_L>` $il.s1$ → ε
    $sl \leftarrow il$
11. `<OR>` → < `<ME>`
    $s1 \leftarrow s2$
12. `<ME>` → =
    $s1 \leftarrow 1$
13. `<ME>` → ε
    $s1 \leftarrow 2$
14. `<OR>` → > `<MA>`
    $s1 \leftarrow s2$
15. `<MA>` → =
    $s1 \leftarrow 3$
16. `<MA>` → ε
    $s1 \leftarrow 4$
17. `<OR>` → = `<IG>`
    $s1 \leftarrow s2$
18. `<IG>` → =
    $s1 \leftarrow 5$
19. `<OR>` → ! `<DI>`
    $s1 \leftarrow s2$
20. `<DI>` → =
    $s1 \leftarrow 6$
21. `<E>` $s1$ → `<T>` `<E-L>`
    $sl \leftarrow s3$, $il \leftarrow s2$
22. `<E-L>` $il.s1$ → + `<T>` {suma} `<E-L>`
    $s4 \leftarrow s3$, $sl \leftarrow s4$
23. `<E-L>` $il.s1$ → - `<T>` {resta} `<E-L>`
    $s4 \leftarrow s3$, $sl \leftarrow s4$
24. `<E-L>` $il.s1$ → ε
    $sl \leftarrow il$
25. `<T>` → `<P>` `<T-L>`
    $s1 \leftarrow s3$, $il \leftarrow s2$
26. `<T-L>` $il.s1$ → * `<P>` {mul} `<T-L>`
    $s4 \leftarrow s3$, $sl \leftarrow s4$
27. `<T-L>` $il.s1$ → / `<P>` {div} `<T-L>`
    $s4 \leftarrow s3$, $sl \leftarrow s4$
28. `<T-L>` $il.s1$ → ε
    $sl \leftarrow il$
29. `<P>` $s1$ → `<F>` `<P-L>`
    $sl \leftarrow s3$, $il \leftarrow s2$
30. `<P-L>` $il.s1$ → ^ `<F>` {exp} `<P-L>`
    $s4 \leftarrow s3$, $sl \leftarrow s4$
31. `<P-L>` → ε
    $sl \leftarrow il$
32. `<F>` $s1$ → (`<ELO>`)
    $sl \leftarrow s2$
33. `<F>` → I

**{pRelacional}**
Especifica que los operandos de OR Y AND sean el resultado de una expresión relacional. Esto significa que expresiones `5&6` no deben ser reconocidas, cada operando de & o | deben ser expresiones relacionales.

*Ejemplo:*
`5>3 & 3<8` es una secuencia válida.
`5>3 & 3` no es válida, el segundo operando debe ser true o false.

Para esto, en la clase NoTerminal se involucra un nuevo atributo relacional para controlar esta situación.

```java
public class NoTerminal {
    private String nombre;
    private int direc;
    private double valor;
    private boolean valorLogico;
    private boolean relacional; // controlar si un operando es el resultado de una expresión relacional
    // false no es el resultado de una expresión relacional.
    // true si es el resultado de una expresión relacional.
    
    public NoTerminal(NoTerminal i1, NoTerminal i2) {
        // Constructor de la clase
    }
}
Los dos parámetros que son de la clase NoTerminal debe ser evaluado en su atributo relacional, y determinar así, si la secuencia es o no válida.

Implementar un analizador sintáctico con procesamiento descendente en forma no recursiva de una gramática que reconozca una expresión aritmética que tiene los siguientes operandos:

Aritméticos
+, -, *, /, ^

Y adicione los símbolos de acción y atributos para que realice:

El resultado de la expresión

La expresión infija

La expresión postfija

La expresión prefija

La gramática que se va a ampliar para reconocer los operadores anteriores es la siguiente:

<S> → <E> {Respuesta}

<E> → <T> <E-L>

<E-L> → + <T> <E-L>

<E-L> → - <T> <E-L>

<E-L> → ε

<T> → <P> <T-L>

<T-L> → * <P> <T-L>

<T-L> → / <P> <T-L>

<T-L> → ε

<P> → <F> <P-L>

<P-L> → ^ <F> <P-L>

<P-L> → ε

<F> → (<E>)

<F> → I

Analizador sintáctico en forma recursiva 8%

Analizador sintáctico implementado pila o no recursiva 7%

La implementación se debe realizar en lenguaje Python.