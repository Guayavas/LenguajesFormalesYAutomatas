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

        self.sim = self.lex1.dar_elemento(self.indice).dar_tipo() #ejemplo: i+i¬ --> sim = i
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
    # 1. <S> -> <ELO> s1 {resultado} i1
    #
    # Regla de atributos:
    # i1 <- s1
    #
    # <S> no tiene atributo propio.
    # s1 es el atributo sintetizado de <ELO>.
    # proc_elo(s1) calcula el resultado de <ELO>.
    # {resultado} recibe ese resultado como i1.
    # =========================================================


    def proc_s(self):
        match self.sim:
            case "i" | "(":
                s1 = NoTerminal("s1", 0, 0)
                self.proc_elo(s1)

                # {resultado} i1
                # i1 <- s1
                self.resultado(s1)
                return

            case _:
                self.rechace("Error en <S>: se esperaba i o (")

    # =========================================================
    # 2. <ELO> s1 -> <EL2> s2 <ELO_L> i1,s3
    #
    # Reglas de atributos:
    # i1 <- s2
    # s1 <- s3
    #
    # proc_el2(s2) calcula el primer operando lógico.
    # Luego s2 se entrega como heredado i1 a proc_elol().
    # proc_elol(s2, s1) deja el resultado final en s1.
    # =========================================================

    def proc_elo(self, s1):
        match self.sim:
            case "i" | "(":
                s2 = NoTerminal("s2", 0, 0)
                self.proc_el2(s2)

                # i1 <- s2
                self.proc_elol(s2, s1)
                return

            case _:
                self.rechace("Error en <ELO>: se esperaba i o (")

    # =========================================================
    # 3. <ELO_L> i1,s1 -> | <EL2> s2 {pRelacional} i2,i3
    #                      {procOR} i4,i5,s4 <ELO_L> i6,s5
    #
    # Reglas de atributos:
    # i2 <- i1
    # i3 <- s2
    # i4 <- i1
    # i5 <- s2
    # i6 <- s4
    # s1 <- s5
    #
    # i1 ya llega como heredado.
    # proc_el2(s2) calcula el operando derecho.
    # p_relacional(i1, s2, "|") valida que ambos operandos sean relacionales.
    # proc_or_logico(i1, s2, s4) calcula el OR.
    # proc_elol(s4, s1) continúa con el nuevo acumulado.
    #
    # 4. <ELO_L> i1,s1 -> e
    #
    # Regla de atributos:
    # s1 <- i1
    #
    # Si no hay más OR, se copia el acumulado i1 hacia s1.
    # =========================================================

    def proc_elol(self, i1, s1):
        match self.sim:
            case "|":
                self.avance()

                s2 = NoTerminal("s2", 0, 0)
                self.proc_el2(s2)

                # {pRelacional}
                self.p_relacional(i1, s2, "|")

                # {procOR}
                s4 = NoTerminal("s4", 0, 0)
                self.proc_or_logico(i1, s2, s4)

                # i6 <- s4
                self.proc_elol(s4, s1)
                return

            case "¬" | ")":
                # e
                s1.copiar_desde(i1)
                return

            case _:
                self.rechace("Error en <ELO_L>: símbolo no esperado")

    # =========================================================
    # 5. <EL2> s1 -> <ER> s2 <EL2_L> i1,s3
    #
    # Reglas de atributos:
    # i1 <- s2
    # s1 <- s3
    #
    # proc_er(s2) calcula una expresión relacional o aritmética.
    # Luego s2 pasa como heredado i1 hacia proc_el2l().
    # proc_el2l(s2, s1) deja el resultado final en s1.
    # =========================================================

    def proc_el2(self, s1):
        match self.sim:
            case "i" | "(":
                s2 = NoTerminal("s2", 0, 0)
                self.proc_er(s2)

                # i1 <- s2
                self.proc_el2l(s2, s1)
                return

            case _:
                self.rechace("Error en <EL2>: se esperaba i o (")

    # =========================================================
    # 6. <EL2_L> i1,s1 -> & <ER> s2 {pRelacional} i2,i3
    #                      {procAND} i4,i5,s4 <EL2_L> i6,s5
    #
    # Reglas de atributos:
    # i2 <- i1
    # i3 <- s2
    # i4 <- i1
    # i5 <- s2
    # i6 <- s4
    # s1 <- s5
    #
    # i1 ya llega como heredado.
    # proc_er(s2) calcula el operando derecho.
    # p_relacional(i1, s2, "&") valida que ambos operandos sean relacionales.
    # proc_and_logico(i1, s2, s4) calcula el AND.
    # proc_el2l(s4, s1) continúa con el nuevo acumulado.
    #
    # 7. <EL2_L> i1,s1 -> e
    #
    # Regla de atributos:
    # s1 <- i1
    #
    # Si no hay más AND, se copia el acumulado i1 hacia s1.
    # =========================================================

    def proc_el2l(self, i1, s1):
        match self.sim:
            case "&":
                self.avance()

                s2 = NoTerminal("s2", 0, 0)
                self.proc_er(s2)

                # {pRelacional}
                self.p_relacional(i1, s2, "&")

                # {procAND}
                s4 = NoTerminal("s4", 0, 0)
                self.proc_and_logico(i1, s2, s4)

                # i6 <- s4
                self.proc_el2l(s4, s1)
                return

            case "¬" | ")" | "|":
                # e
                s1.copiar_desde(i1)
                return

            case _:
                self.rechace("Error en <EL2_L>: símbolo no esperado")

    # =========================================================
    # 8. <ER> s1 -> <E> s2 <ER_L> i1,s3
    #
    # Reglas de atributos:
    # i1 <- s2
    # s1 <- s3
    #
    # proc_e(s2) calcula la expresión aritmética izquierda.
    # Luego s2 pasa como heredado i1 hacia proc_erl().
    # proc_erl(s2, s1) decide si hay comparación o si aplica vacío.
    # =========================================================

    def proc_er(self, s1):
        match self.sim:
            case "i" | "(":
                s2 = NoTerminal("s2", 0, 0)
                self.proc_e(s2)

                # i1 <- s2
                self.proc_erl(s2, s1)
                return

            case _:
                self.rechace("Error en <ER>: se esperaba i o (")

    # =========================================================
    # 9. <ER_L> i1,s1 -> <OR> s2 <E> s3 {pComparar} i2,i3,i4,s4
    #
    # Reglas de atributos:
    # i2 <- i1
    # i3 <- s3
    # i4 <- s2
    # s1 <- s4
    #
    # i1 ya contiene la expresión aritmética izquierda.
    # proc_or(s2) obtiene el código del operador relacional.
    # proc_e(s3) calcula la expresión aritmética derecha.
    # p_comparar(i1, s3, s2, s4) compara ambos lados.
    # s1 copia el resultado lógico desde s4.
    #
    # 10. <ER_L> i1,s1 -> e
    #
    # Regla de atributos:
    # s1 <- i1
    #
    # Si no hay operador relacional, se conserva el valor aritmético.
    # =========================================================

    def proc_erl(self, i1, s1):
        match self.sim:
            case "<" | ">" | "=" | "!":
                s2 = NoTerminal("s2", 0, 0)
                self.proc_or(s2)

                s3 = NoTerminal("s3", 0, 0)
                self.proc_e(s3)

                # {pComparar}
                s4 = NoTerminal("s4", 0, 0)
                self.p_comparar(i1, s3, s2, s4)

                s1.copiar_desde(s4)
                return

            case "¬" | ")" | "&" | "|":
                # e
                s1.copiar_desde(i1)
                return

            case _:
                self.rechace("Error en <ER_L>: símbolo no esperado")

    # =========================================================
    # 11. <OR> s1 -> < <ME> s2
    #
    # Regla de atributos:
    # s1 <- s2
    #
    # 14. <OR> s1 -> > <MA> s2
    #
    # Regla de atributos:
    # s1 <- s2
    #
    # 17. <OR> s1 -> = <IG> s2
    #
    # Regla de atributos:
    # s1 <- s2
    #
    # 19. <OR> s1 -> ! <DI> s2
    #
    # Regla de atributos:
    # s1 <- s2
    #
    # Según el símbolo actual se reconoce <, >, = o !.
    # Luego ME, MA, IG o DI completan el operador relacional.
    # =========================================================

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

    # =========================================================
    # 12. <ME> s1 -> =
    #
    # Regla de atributos:
    # s1 <- 1
    # Código 1 = <=
    #
    # 13. <ME> s1 -> e
    #
    # Regla de atributos:
    # s1 <- 2
    # Código 2 = <
    #
    # Si después de < viene =, el operador es <=.
    # Si no viene = y lo siguiente puede iniciar una expresión, el operador es <.
    # =========================================================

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

    # =========================================================
    # 15. <MA> s1 -> =
    #
    # Regla de atributos:
    # s1 <- 3
    # Código 3 = >=
    #
    # 16. <MA> s1 -> e
    #
    # Regla de atributos:
    # s1 <- 4
    # Código 4 = >
    #
    # Si después de > viene =, el operador es >=.
    # Si no viene = y lo siguiente puede iniciar una expresión, el operador es >.
    # =========================================================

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

    # =========================================================
    # 18. <IG> s1 -> =
    #
    # Regla de atributos:
    # s1 <- 5
    # Código 5 = ==
    #
    # Después de leer =, se exige otro = para formar ==.
    # =========================================================

    def proc_ig(self, s1):
        match self.sim:
            case "=":
                self.avance()
                s1.set_valor_numero(5)
                return

            case _:
                self.rechace("Error en <IG>: se esperaba =")

    # =========================================================
    # 20. <DI> s1 -> =
    #
    # Regla de atributos:
    # s1 <- 6
    # Código 6 = !=
    #
    # Después de leer !, se exige = para formar !=.
    # =========================================================

    def proc_di(self, s1):
        match self.sim:
            case "=":
                self.avance()
                s1.set_valor_numero(6)
                return

            case _:
                self.rechace("Error en <DI>: se esperaba =")

    # =========================================================
    # 21. <E> s1 -> <T> s2 <E_L> i1,s3
    #
    # Reglas de atributos:
    # i1 <- s2
    # s1 <- s3
    #
    # proc_t(s2) calcula el primer término.
    # Luego s2 se entrega como heredado i1 a proc_el().
    # proc_el(s2, s1) procesa sumas/restas y deja el resultado en s1.
    # =========================================================

    def proc_e(self, s1):
        match self.sim:
            case "i" | "(":
                s2 = NoTerminal("s2", 0, 0)
                self.proc_t(s2)

                # i1 <- s2
                self.proc_el(s2, s1)
                return

            case _:
                self.rechace("Error en <E>: se esperaba i o (")

    # =========================================================
    # 22. <E_L> i1,s1 -> + <T> s2 {suma} i2,i3,s3 <E_L> i4,s4
    #
    # Reglas de atributos:
    # i2 <- i1
    # i3 <- s2
    # i4 <- s3
    # s1 <- s4
    #
    # i1 es el acumulado anterior.
    # proc_t(s2) calcula el término derecho.
    # suma(i1, s2, s3) calcula s3 <- i1 + s2.
    # proc_el(s3, s1) continúa con el nuevo acumulado.
    #
    # 23. <E_L> i1,s1 -> - <T> s2 {resta} i2,i3,s3 <E_L> i4,s4
    #
    # Reglas de atributos:
    # i2 <- i1
    # i3 <- s2
    # i4 <- s3
    # s1 <- s4
    #
    # resta(i1, s2, s3) calcula s3 <- i1 - s2.
    # proc_el(s3, s1) continúa con el nuevo acumulado.
    #
    # 24. <E_L> i1,s1 -> e
    #
    # Regla de atributos:
    # s1 <- i1
    #
    # Si no hay más + o -, se copia el acumulado i1 hacia s1.
    # =========================================================

    def proc_el(self, i1, s1):
        match self.sim:
            case "+":
                self.avance()

                s2 = NoTerminal("s2", 0, 0)
                self.proc_t(s2)

                # {suma}
                s3 = NoTerminal("s3", 0, 0)
                self.suma(i1, s2, s3)

                # i4 <- s3
                self.proc_el(s3, s1)
                return

            case "-":
                self.avance()

                s2 = NoTerminal("s2", 0, 0)
                self.proc_t(s2)

                # {resta}
                s3 = NoTerminal("s3", 0, 0)
                self.resta(i1, s2, s3)

                # i4 <- s3
                self.proc_el(s3, s1)
                return

            case "¬" | "&" | "|" | ">" | "<" | "=" | "!" | ")":
                # e
                s1.copiar_desde(i1)
                return

            case _:
                self.rechace("Error en <E_L>: símbolo no esperado")

    # =========================================================
    # 25. <T> s1 -> <P> s2 <T_L> i1,s3
    #
    # Reglas de atributos:
    # i1 <- s2
    # s1 <- s3
    #
    # proc_p(s2) calcula el primer factor.
    # Luego s2 se entrega como heredado i1 a proc_tl().
    # proc_tl(s2, s1) procesa multiplicaciones/divisiones.
    # =========================================================

    def proc_t(self, s1):
        match self.sim:
            case "i" | "(":
                s2 = NoTerminal("s2", 0, 0)
                self.proc_p(s2)

                # i1 <- s2
                self.proc_tl(s2, s1)
                return

            case _:
                self.rechace("Error en <T>: se esperaba i o (")

    # =========================================================
    # 26. <T_L> i1,s1 -> * <P> s2 {mul} i2,i3,s3 <T_L> i4,s4
    #
    # Reglas de atributos:
    # i2 <- i1
    # i3 <- s2
    # i4 <- s3
    # s1 <- s4
    #
    # i1 es el acumulado anterior.
    # proc_p(s2) calcula el factor derecho.
    # mul(i1, s2, s3) calcula s3 <- i1 * s2.
    # proc_tl(s3, s1) continúa con el nuevo acumulado.
    #
    # 27. <T_L> i1,s1 -> / <P> s2 {div} i2,i3,s3 <T_L> i4,s4
    #
    # Reglas de atributos:
    # i2 <- i1
    # i3 <- s2
    # i4 <- s3
    # s1 <- s4
    #
    # div(i1, s2, s3) calcula s3 <- i1 / s2.
    # proc_tl(s3, s1) continúa con el nuevo acumulado.
    #
    # 28. <T_L> i1,s1 -> e
    #
    # Regla de atributos:
    # s1 <- i1
    #
    # Si no hay más * o /, se copia el acumulado i1 hacia s1.
    # =========================================================

    def proc_tl(self, i1, s1):
        match self.sim:
            case "*":
                self.avance()

                s2 = NoTerminal("s2", 0, 0)
                self.proc_p(s2)

                # {mul}
                s3 = NoTerminal("s3", 0, 0)
                self.mul(i1, s2, s3)

                # i4 <- s3
                self.proc_tl(s3, s1)
                return

            case "/":
                self.avance()

                s2 = NoTerminal("s2", 0, 0)
                self.proc_p(s2)

                # {div}
                s3 = NoTerminal("s3", 0, 0)
                self.div(i1, s2, s3)

                # i4 <- s3
                self.proc_tl(s3, s1)
                return

            case "¬" | "&" | "|" | ">" | "<" | "=" | "!" | ")" | "+" | "-":
                # e
                s1.copiar_desde(i1)
                return

            case _:
                self.rechace("Error en <T_L>: símbolo no esperado")

    # =========================================================
    # 29. <P> s1 -> <F> s2 <P_L> i1,s3
    #
    # Reglas de atributos:
    # i1 <- s2
    # s1 <- s3
    #
    # proc_f(s2) calcula la base inicial.
    # Luego s2 se entrega como heredado i1 a proc_pl().
    # proc_pl(s2, s1) procesa las potencias de forma acumulativa.
    # =========================================================

    def proc_p(self, s1):
        match self.sim:
            case "i" | "(":
                s2 = NoTerminal("s2", 0, 0)
                self.proc_f(s2)

                # i1 <- s2
                self.proc_pl(s2, s1)
                return

            case _:
                self.rechace("Error en <P>: se esperaba i o (")

    # =========================================================
    # 30. <P_L> i1,s1 -> ^ <F> s2 {exp} i2,i3,s3 <P_L> i4,s4
    #
    # Reglas de atributos:
    # i2 <- i1
    # i3 <- s2
    # i4 <- s3
    # s1 <- s4
    #
    # i1 es la base acumulada.
    # proc_f(s2) calcula solo el factor derecho de la potencia.
    # exp(i1, s2, s3) calcula s3 <- i1 ^ s2.
    #
    # Luego s3 se entrega como nuevo acumulado a proc_pl().
    # Así:
    # 2 ^ 3 ^ 2 = (2 ^ 3) ^ 2
    #
    # 31. <P_L> i1,s1 -> e
    #
    # Regla de atributos:
    # s1 <- i1
    # =========================================================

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

    # =========================================================
    # 32. <F> s1 -> ( <ELO> s2 )
    #
    # Regla de atributos:
    # s1 <- s2
    #
    # Se consume '('.
    # proc_elo(s2) calcula la expresión interna.
    # Se exige ')'.
    # s1 copia el resultado de s2.
    #
    # 33. <F> s1 -> I x
    #
    # Regla de atributos:
    # s1 <- x
    #
    # Se toma el valor real del token i desde el léxico.
    # Ese valor se guarda en s1.
    # =========================================================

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
                s1.set_valor_numero(elemento.dar_valor()) #elemento("i", 34.5, 0)

                #s1=NoTerminal("s1", 0, 0) -> s1.set_valor_numero(34.5) -> NoTerminal("s1", 34.5, 0)
                print("Valor del i =", s1.valor)

                self.avance()
                return

            case _:
                self.rechace("Error en <F>: se esperaba i o (")

    # =========================================================
    # ACCIONES SEMÁNTICAS
    #
    # {suma}:       s3 <- i1 + i2
    # {resta}:      s3 <- i1 - i2
    # {mul}:        s3 <- i1 * i2
    # {div}:        s3 <- i1 / i2
    # {exp}:        s3 <- i1 ^ i2
    #
    # {pComparar}:  compara i1 e i3 usando el operador i4.
    #               i4 = 1 significa <=
    #               i4 = 2 significa <
    #               i4 = 3 significa >=
    #               i4 = 4 significa >
    #               i4 = 5 significa ==
    #               i4 = 6 significa !=
    #
    # {pRelacional}: valida que los operandos de & y | sean relacionales.
    # {procAND}:      s3 <- i1 AND i2
    # {procOR}:       s3 <- i1 OR i2
    # =========================================================

    def validar_numerico(self, a, b, nombre_accion):
        if a.relacional or b.relacional:
            self.rechace(
                f"Error en {{{nombre_accion}}}: no se puede operar aritméticamente con valores lógicos"
            )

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
            self.rechace(
                f"Error en {{pRelacional}}: los operandos de '{operador_logico}' deben ser relacionales"
            )

    def proc_and_logico(self, i1, i2, s3):
        print("Elementos AND", i1.valor_logico, " ", i2.valor_logico)

        s3.set_valor_logico(i1.valor_logico and i2.valor_logico)

    def proc_or_logico(self, i1, i2, s3):
        print("Elementos OR", i1.valor_logico, " ", i2.valor_logico)

        s3.set_valor_logico(i1.valor_logico or i2.valor_logico)

    def p_comparar(self, i1, i3, i4, s4):
        if i1.relacional or i3.relacional:
            self.rechace(
                "Error en {pComparar}: los operandos relacionales deben ser numéricos"
            )

        codigo = int(i4.valor)

        if codigo == 1:
            operador = "<="
            resultado = i1.valor <= i3.valor
        elif codigo == 2:
            operador = "<"
            resultado = i1.valor < i3.valor
        elif codigo == 3:
            operador = ">="
            resultado = i1.valor >= i3.valor
        elif codigo == 4:
            operador = ">"
            resultado = i1.valor > i3.valor
        elif codigo == 5:
            operador = "=="
            resultado = i1.valor == i3.valor
        elif codigo == 6:
            operador = "!="
            resultado = i1.valor != i3.valor
        else:
            self.rechace("Error en {pComparar}: operador relacional inválido")

        print("Elementos a comparar", i1.valor, operador, i3.valor)

        s4.set_valor_logico(resultado)

    def resultado(self, i1):
        self.resultado_final = NoTerminal("resultado", 0, 0)
        self.resultado_final.copiar_desde(i1)

    # =========================================================
    # ANÁLISIS LÉXICO
    #
    # Esta fase recorre la cadena carácter por carácter.
    # Si encuentra una secuencia numérica como 543 o 2.345,
    # la agrupa en un solo token i y conserva su valor real.
    #
    # Ejemplo:
    # Entrada original: 34.5+2
    # Tokens:
    # Elemento("i", 34.5, 0)
    # Elemento("+", 0, 1)
    # Elemento("i", 2.0, 2)
    # Elemento("¬", 0, 3)
    #
    # Cadena léxica:
    # i+i¬
    # =========================================================

    def analisis_lexico(self):
        # ejemplo: " 34.5+2+3-23 -> i + i + i - i"
        cadena = self.cadena_original.replace(" ", "")

        if not cadena.endswith("¬"):
            cadena += "¬"
        i = 0
        indice = 0

        while i < len(cadena) and cadena[i] != "¬":
            simbolo = cadena[i]

            if simbolo in self.cad_digitos:
                numero = ""

                # Reconoce un número completo que puede tener parte entera y decimal.
                # Ejemplos válidos: 543, 2.345, 34.5
                while i < len(cadena) and cadena[i] in self.cad_digitos:
                    numero += cadena[i]
                    #3454 + 2
                    #3
                    #34
                    #345
                    #3454
                    #34.5.4.2
                    i += 1


                numero_normalizado = numero.replace(",", ".")

                if self.determinar_numero(numero_normalizado): #24.5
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
        # Estados del autómata:
        # 1 = inicio
        # 2 = parte entera válida
        # 3 = punto decimal leído, falta decimal
        # 4 = parte decimal válida
        # Finales válidos: 2 y 4

        estado = 1
        i = 0
        valido = True

        while i < len(numero) and valido:
            simbolo = numero[i]

            match simbolo:
                case "0" | "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9":
                    match estado:
                        case 1:
                            estado = 2
                            i += 1

                        case 2:
                            estado = 2
                            i += 1
                            

                        case 3:
                            estado = 4
                            i += 1

                        case 4:
                            estado = 4
                            i += 1

                case ".":
                    match estado:
                        case 1 | 3 | 4: 
                            valido = False

                        case 2:
                            estado = 3 
                            i += 1

                case _:
                    valido = False

        # Estados finales válidos:
        # estado 2 = entero válido, ejemplo: 543
        # estado 4 = decimal válido, ejemplo: 2.345
        return valido and (estado == 2 or estado == 4)

    # =========================================================
    # CONTROL DE AVANCE Y ERROR
    # =========================================================

    def avance(self):
        self.indice += 1

        if self.indice < self.lex1.dar_tamaño_cadena():
            self.sim = self.lex1.dar_elemento(self.indice).dar_tipo()
            self.cadavance += self.sim
            print("Cadena procesada:", self.cadavance)

    def rechace(self, mensaje):
        raise SyntaxError(mensaje)
