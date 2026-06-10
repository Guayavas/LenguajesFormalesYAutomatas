# Código Completo Comentado: Analizador Sintáctico (Punto 1)

Este documento unifica todo el código fuente del proyecto en un solo lugar, organizado por el orden lógico de ejecución y con explicaciones avanzadas sobre la implementación.

---

## 1. Clase `Elemento` (`elemento.py`)
**Propósito:** Define la unidad mínima de información (Token). Cada vez que el léxico reconoce algo, lo empaqueta aquí.

```python
class Elemento:
    def __init__(self, tipo, valor=0, indice=0):
        self.tipo = tipo      # El símbolo gramatical (ej. 'i', '+', '&')
        self.valor = valor    # El valor numérico real si es un número ('i')
        self.indice = indice  # Posición en la cadena original

    def dar_tipo(self):
        return self.tipo

    def dar_valor(self):
        return self.valor

    def dar_indice(self):
        return self.indice
```
*Explicación avanzada:* El uso de un `indice` permite que, en caso de error, el parser pueda informar exactamente en qué posición de la cadena ocurrió el fallo. El `tipo` es lo que usa la gramática para hacer los `match` en el parser.

---

## 2. Clase `Lexico` (`lexico.py`)
**Propósito:** Es un contenedor que gestiona la lista de tokens generados. Facilita la navegación durante el análisis sintáctico.

```python
class Lexico:
    def __init__(self):
        self.cadena = [] # Almacena objetos de la clase Elemento

    def adicionar_elemento(self, elemento):
        self.cadena.append(elemento)

    def dar_elemento(self, indice):
        return self.cadena[indice]

    def dar_tamaño_cadena(self):
        return len(self.cadena)

    def cadena_lexico(self):
        cadena = ""
        for elemento in self.cadena:
            cadena += elemento.dar_tipo()
        return cadena

    def mostrar_lexico(self):
        for elemento in self.cadena:
            print(
                "Tipo",
                elemento.dar_tipo(),
                "Valor",
                elemento.dar_valor(),
                "Indice",
                elemento.dar_indice(),
            )

        print("cadena", self.cadena_lexico())
```

---

## 3. Clase `NoTerminal` (`no_terminal.py`)
**Propósito:** Gestionar los atributos heredados y sintetizados. Es el "objeto de datos" que fluye entre las funciones del parser.

```python
class NoTerminal:
    def __init__(self, nombre="", direc=0, valor=0):
        self.nombre = nombre  # Identificador para rastreo (ej. "s1", "i1")
        self.direc = direc    # Usado principalmente en el punto 2 (stack)

        self.valor = valor    # Almacena el valor numérico actual
        self.valor_logico = False # Almacena el resultado de comparaciones (True/False)

        # Atributo relacional: Crucial para validar que & y | solo reciban booleanos.
        self.relacional = False

    def set_valor_numero(self, valor):
        self.valor = valor
        self.valor_logico = bool(valor)
        self.relacional = False

    def set_valor_logico(self, valor_logico):
        self.valor = valor_logico
        self.valor_logico = valor_logico
        self.relacional = True

    def copiar_desde(self, otro):
        self.valor = otro.valor
        self.valor_logico = otro.valor_logico
        self.relacional = otro.relacional
```

---

## 4. Clase Principal `ParserRecursivo` (`parser_recursivo.py`)
Este archivo contiene la lógica principal. Se presenta completo a continuación.

```python
from elemento import Elemento
from lexico import Lexico
from no_terminal import NoTerminal


class ParserRecursivo:
    def __init__(self, cadena):
        self.cadena_original = cadena
        self.cad_digitos = "0123456789.,"

        self.lex1 = Lexico()
        self.indice = 0
        self.sim = ""
        self.cadavance = ""

    # =========================================================
    # MÉTODO PRINCIPAL
    # =========================================================

    def analizar(self):
        self.analisis_lexico()

        self.lex1.mostrar_lexico()

        self.sim = self.lex1.dar_elemento(self.indice).dar_tipo()
        self.cadavance += self.sim

        self.resultado_final = None

        self.proc_s()

        if self.sim == "¬":
            print("\nSe acepta la secuencia")

            if self.resultado_final.relacional:
                print("Resultado =", self.resultado_final.valor_logico)
            else:
                print("Resultado =", self.resultado_final.valor)

            return self.resultado_final

        self.rechace("La cadena no terminó correctamente")

    # =========================================================
    # IMPLEMENTACIÓN DE REGLAS GRAMATICALES (1-33)
    # =========================================================

    def proc_s(self):
        match self.sim:
            case "i" | "(":
                s1 = NoTerminal("s1", 0, 0)
                self.proc_elo(s1)
                self.resultado(s1)
                return
            case _:
                self.rechace("Error en <S>: se esperaba i o (")

    def proc_elo(self, s1):
        match self.sim:
            case "i" | "(":
                s2 = NoTerminal("s2", 0, 0)
                self.proc_el2(s2)
                self.proc_elol(s2, s1)
                return
            case _:
                self.rechace("Error en <ELO>: se esperaba i o (")

    def proc_elol(self, i1, s1):
        match self.sim:
            case "|":
                self.avance()
                s2 = NoTerminal("s2", 0, 0)
                self.proc_el2(s2)
                self.p_relacional(i1, s2, "|")
                s4 = NoTerminal("s4", 0, 0)
                self.proc_or_logico(i1, s2, s4)
                self.proc_elol(s4, s1)
                return
            case "¬" | ")":
                s1.copiar_desde(i1)
                return
            case _:
                self.rechace("Error en <ELO_L>: símbolo no esperado")

    def proc_el2(self, s1):
        match self.sim:
            case "i" | "(":
                s2 = NoTerminal("s2", 0, 0)
                self.proc_er(s2)
                self.proc_el2l(s2, s1)
                return
            case _:
                self.rechace("Error en <EL2>: se esperaba i o (")

    def proc_el2l(self, i1, s1):
        match self.sim:
            case "&":
                self.avance()
                s2 = NoTerminal("s2", 0, 0)
                self.proc_er(s2)
                self.p_relacional(i1, s2, "&")
                s4 = NoTerminal("s4", 0, 0)
                self.proc_and_logico(i1, s2, s4)
                self.proc_el2l(s4, s1)
                return
            case "¬" | ")" | "|":
                s1.copiar_desde(i1)
                return
            case _:
                self.rechace("Error en <EL2_L>: símbolo no esperado")

    def proc_er(self, s1):
        match self.sim:
            case "i" | "(":
                s2 = NoTerminal("s2", 0, 0)
                self.proc_e(s2)
                self.proc_erl(s2, s1)
                return
            case _:
                self.rechace("Error en <ER>: se esperaba i o (")

    def proc_erl(self, i1, s1):
        match self.sim:
            case "<" | ">" | "=" | "!":
                s2 = NoTerminal("s2", 0, 0)
                self.proc_or(s2)
                s3 = NoTerminal("s3", 0, 0)
                self.proc_e(s3)
                s4 = NoTerminal("s4", 0, 0)
                self.p_comparar(i1, s3, s2, s4)
                s1.copiar_desde(s4)
                return
            case "¬" | ")" | "&" | "|":
                s1.copiar_desde(i1)
                return
            case _:
                self.rechace("Error en <ER_L>: símbolo no esperado")

    def proc_or(self, s1):
        match self.sim:
            case "<":
                self.avance()
                s2 = NoTerminal("s2", 0, 0)
                self.proc_me(s2)
                s1.copiar_desde(s2)
                return
            case ">":
                self.avance()
                s2 = NoTerminal("s2", 0, 0)
                self.proc_ma(s2)
                s1.copiar_desde(s2)
                return
            case "=":
                self.avance()
                s2 = NoTerminal("s2", 0, 0)
                self.proc_ig(s2)
                s1.copiar_desde(s2)
                return
            case "!":
                self.avance()
                s2 = NoTerminal("s2", 0, 0)
                self.proc_di(s2)
                s1.copiar_desde(s2)
                return
            case _:
                self.rechace("Error en <OR>: se esperaba operador relacional")

    def proc_me(self, s1):
        match self.sim:
            case "=":
                self.avance()
                s1.set_valor_numero(1)
                return
            case "i" | "(":
                s1.set_valor_numero(2)
                return
            case _:
                self.rechace("Error en <ME>: se esperaba =, i o (")

    def proc_ma(self, s1):
        match self.sim:
            case "=":
                self.avance()
                s1.set_valor_numero(3)
                return
            case "i" | "(":
                s1.set_valor_numero(4)
                return
            case _:
                self.rechace("Error en <MA>: se esperaba =, i o (")

    def proc_ig(self, s1):
        match self.sim:
            case "=":
                self.avance()
                s1.set_valor_numero(5)
                return
            case _:
                self.rechace("Error en <IG>: se esperaba =")

    def proc_di(self, s1):
        match self.sim:
            case "=":
                self.avance()
                s1.set_valor_numero(6)
                return
            case _:
                self.rechace("Error en <DI>: se esperaba =")

    def proc_e(self, s1):
        match self.sim:
            case "i" | "(":
                s2 = NoTerminal("s2", 0, 0)
                self.proc_t(s2)
                self.proc_el(s2, s1)
                return
            case _:
                self.rechace("Error en <E>: se esperaba i o (")

    def proc_el(self, i1, s1):
        match self.sim:
            case "+":
                self.avance()
                s2 = NoTerminal("s2", 0, 0)
                self.proc_t(s2)
                s3 = NoTerminal("s3", 0, 0)
                self.suma(i1, s2, s3)
                self.proc_el(s3, s1)
                return
            case "-":
                self.avance()
                s2 = NoTerminal("s2", 0, 0)
                self.proc_t(s2)
                s3 = NoTerminal("s3", 0, 0)
                self.resta(i1, s2, s3)
                self.proc_el(s3, s1)
                return
            case "¬" | "&" | "|" | ">" | "<" | "=" | "!" | ")":
                s1.copiar_desde(i1)
                return
            case _:
                self.rechace("Error en <E_L>: símbolo no esperado")

    def proc_t(self, s1):
        match self.sim:
            case "i" | "(":
                s2 = NoTerminal("s2", 0, 0)
                self.proc_p(s2)
                self.proc_tl(s2, s1)
                return
            case _:
                self.rechace("Error en <T>: se esperaba i o (")

    def proc_tl(self, i1, s1):
        match self.sim:
            case "*":
                self.avance()
                s2 = NoTerminal("s2", 0, 0)
                self.proc_p(s2)
                s3 = NoTerminal("s3", 0, 0)
                self.mul(i1, s2, s3)
                self.proc_tl(s3, s1)
                return
            case "/":
                self.avance()
                s2 = NoTerminal("s2", 0, 0)
                self.proc_p(s2)
                s3 = NoTerminal("s3", 0, 0)
                self.div(i1, s2, s3)
                self.proc_tl(s3, s1)
                return
            case "¬" | "&" | "|" | ">" | "<" | "=" | "!" | ")" | "+" | "-":
                s1.copiar_desde(i1)
                return
            case _:
                self.rechace("Error en <T_L>: símbolo no esperado")

    def proc_p(self, s1):
        match self.sim:
            case "i" | "(":
                s2 = NoTerminal("s2", 0, 0)
                self.proc_f(s2)
                self.proc_pl(s2, s1)
                return
            case _:
                self.rechace("Error en <P>: se esperaba i o (")

    def proc_pl(self, i1, s1):
        match self.sim:
            case "^":
                self.avance()
                s2 = NoTerminal("s2", 0, 0)
                self.proc_f(s2)
                s3 = NoTerminal("s3", 0, 0)
                self.exp(i1, s2, s3)
                self.proc_pl(s3, s1)
                return
            case "¬" | "&" | "|" | ">" | "<" | "=" | "!" | ")" | "+" | "-" | "*" | "/":
                s1.copiar_desde(i1)
                return
            case _:
                self.rechace("Error en <P_L>: símbolo no esperado")

    def proc_f(self, s1):
        match self.sim:
            case "(":
                self.avance()
                s2 = NoTerminal("s2", 0, 0)
                self.proc_elo(s2)
                if self.sim == ")":
                    self.avance()
                    s1.copiar_desde(s2)
                    return
                self.rechace("Error en <F>: falta cerrar paréntesis")
            case "i":
                elemento = self.lex1.dar_elemento(self.indice)
                s1.set_valor_numero(elemento.dar_valor())
                print("Valor del i =", s1.valor)
                self.avance()
                return
            case _:
                self.rechace("Error en <F>: se esperaba i o (")

    # =========================================================
    # ACCIONES SEMÁNTICAS (Lógica de negocio y validación)
    # =========================================================

    def validar_numerico(self, a, b, nombre_accion):
        if a.relacional or b.relacional:
            self.rechace(f"Error en {{{nombre_accion}}}: no se puede operar aritméticamente con valores lógicos")

    def suma(self, i1, i2, s3):
        self.validar_numerico(i1, i2, "suma")
        print("Elementos a sumar", i1.valor, " ", i2.valor)
        s3.set_valor_numero(i1.valor + i2.valor)

    def resta(self, i1, i2, s3):
        self.validar_numerico(i1, i2, "resta")
        print("Elementos a restar", i1.valor, " ", i2.valor)
        s3.set_valor_numero(i1.valor - i2.valor)

    def mul(self, i1, i2, s3):
        self.validar_numerico(i1, i2, "mul")
        print("Elementos a multiplicar", i1.valor, " ", i2.valor)
        s3.set_valor_numero(i1.valor * i2.valor)

    def div(self, i1, i2, s3):
        self.validar_numerico(i1, i2, "div")
        if i2.valor == 0:
            self.rechace("Error en {div}: división entre cero")
        print("Elementos a dividir", i1.valor, " ", i2.valor)
        s3.set_valor_numero(i1.valor / i2.valor)

    def exp(self, i1, i2, s3):
        self.validar_numerico(i1, i2, "exp")
        print("Elementos a potenciar", i1.valor, " ", i2.valor)
        s3.set_valor_numero(i1.valor**i2.valor)

    def p_relacional(self, i1, i2, operador_logico):
        if not i1.relacional or not i2.relacional:
            self.rechace(f"Error en {{pRelacional}}: los operandos de '{operador_logico}' deben ser relacionales")

    def proc_and_logico(self, i1, i2, s3):
        print("Elementos AND", i1.valor_logico, " ", i2.valor_logico)
        s3.set_valor_logico(i1.valor_logico and i2.valor_logico)

    def proc_or_logico(self, i1, i2, s3):
        print("Elementos OR", i1.valor_logico, " ", i2.valor_logico)
        s3.set_valor_logico(i1.valor_logico or i2.valor_logico)

    def p_comparar(self, i1, i3, i4, s4):
        if i1.relacional or i3.relacional:
            self.rechace("Error en {pComparar}: los operandos relacionales deben ser numéricos")
        codigo = int(i4.valor)
        if codigo == 1:
            operador, resultado = "<=", i1.valor <= i3.valor
        elif codigo == 2:
            operador, resultado = "<", i1.valor < i3.valor
        elif codigo == 3:
            operador, resultado = ">=", i1.valor >= i3.valor
        elif codigo == 4:
            operador, resultado = ">", i1.valor > i3.valor
        elif codigo == 5:
            operador, resultado = "==", i1.valor == i3.valor
        elif codigo == 6:
            operador, resultado = "!=", i1.valor != i3.valor
        else:
            self.rechace("Error en {pComparar}: operador relacional inválido")
        print("Elementos a comparar", i1.valor, operador, i3.valor)
        s4.set_valor_logico(resultado)

    def resultado(self, i1):
        self.resultado_final = NoTerminal("resultado", 0, 0)
        self.resultado_final.copiar_desde(i1)

    # =========================================================
    # ANÁLISIS LÉXICO (Automáta de estados para números)
    # =========================================================

    def analisis_lexico(self):
        cadena = self.cadena_original.replace(" ", "")
        if not cadena.endswith("¬"): cadena += "¬"
        i = 0
        indice = 0
        while i < len(cadena) and cadena[i] != "¬":
            simbolo = cadena[i]
            if simbolo in self.cad_digitos:
                numero = ""
                while i < len(cadena) and cadena[i] in self.cad_digitos:
                    numero += cadena[i]
                    i += 1
                numero_normalizado = numero.replace(",", ".")
                if self.determinar_numero(numero_normalizado):
                    valor = float(numero_normalizado)
                    self.lex1.adicionar_elemento(Elemento("i", valor, indice))
                    indice += 1
                else:
                    self.rechace(f"Número inválido: {numero}")
            else:
                if simbolo not in "+-*/^<>=!|&()":
                    self.rechace(f"Símbolo no permitido: {simbolo}")
                self.lex1.adicionar_elemento(Elemento(simbolo, 0, indice))
                indice += 1
                i += 1
        self.lex1.adicionar_elemento(Elemento("¬", 0, indice))

    def determinar_numero(self, numero):
        estado, i, valido = 1, 0, True
        while i < len(numero) and valido:
            simbolo = numero[i]
            match simbolo:
                case "0"|"1"|"2"|"3"|"4"|"5"|"6"|"7"|"8"|"9":
                    if estado == 1: estado = 2
                    elif estado == 3: estado = 4
                    i += 1
                case ".":
                    if estado == 2: estado = 3
                    else: valido = False
                    i += 1
                case _: valido = False
        return valido and (estado == 2 or estado == 4)

    def avance(self):
        self.indice += 1
        if self.indice < self.lex1.dar_tamaño_cadena():
            self.sim = self.lex1.dar_elemento(self.indice).dar_tipo()
            self.cadavance += self.sim
            print("Cadena procesada:", self.cadavance)

    def rechace(self, mensaje):
        raise SyntaxError(mensaje)
```

---

## 5. Script de Inicio (`main.py`)
**Propósito:** Punto de entrada para ejecutar el analizador.

```python
from parser_recursivo import ParserRecursivo


def probar(cadena):
    print("\n====================================")
    print("Entrada:", cadena)

    try:
        parser = ParserRecursivo(cadena)
        parser.analizar()

    except SyntaxError as error:
        print("Se rechaza la secuencia")
        print(error)


if __name__ == "__main__":
    # Expresiones de prueba por defecto
    pruebas = [
        "(25.5 + 30.2) + 50",
        "((5.5 / 3) + 10) > 20 & 20.5 < 10"
    ]

    for prueba in pruebas:
        probar(prueba)
```

---

## Resumen de Flujo Global
1. **`main.py`** instancia **`ParserRecursivo`**.
2. **`analisis_lexico()`** descompone el texto en una lista de **`Elemento`** (tokens) almacenados en **`Lexico`**.
3. El Parser inicia en **`proc_s()`**, descendiendo por los niveles de precedencia (OR -> AND -> Relacional -> Aritmética).
4. Cada nivel utiliza objetos **`NoTerminal`** para manejar valores y banderas (como `relacional`).
5. Las **Acciones Semánticas** realizan los cálculos reales y aseguran la coherencia de tipos (ej. no sumar booleanos).
6. Al llegar al símbolo de fin (`¬`), el resultado final se sintetiza hasta la raíz.
