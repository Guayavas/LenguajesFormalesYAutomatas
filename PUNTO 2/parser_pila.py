from elemento import Elemento
from lexico import Lexico
from no_terminal import NoTerminal
from analizador import Analizador


class ParserPila:
    def __init__(self, cadena):
        self.cadena_original = cadena

        # Se permite punto o coma decimal.
        self.cad_digitos = "0123456789.,"

        # Control de la cadena léxica.
        self.indice = 0
        self.sim = ""
        self.cadavance = ""

        self.lex1 = Lexico()
        self.analizador = Analizador()

        self.resultado_final = None
        self.numero_paso = 1

    # =========================================================
    # MÉTODO PRINCIPAL
    # =========================================================

    def analizar(self):
        self.analisis_lexico()

        self.sim = self.lex1.dar_elemento(self.indice).dar_tipo()
        self.cadavance = self.sim

        # Pila inicial: fondo v y símbolo inicial s.
        v = NoTerminal("v", 0, None)
        s = NoTerminal("s", 0, None)

        self.analizador.adicionar_nodo(v)
        self.analizador.adicionar_nodo(s)

        print("\nPILA INICIAL")
        self.mostrar_pila_detallada()

        while True:
            nt = self.analizador.getnode(self.analizador.ultimo())

            if nt.get_nombre() == "v":
                break

            self.despachar()

        if self.sim == "¬":
            print("Se acepta la secuencia")
            return self.resultado_final

        self.rechace("La cadena no terminó correctamente")

    # =========================================================
    # IMPRESIÓN DETALLADA
    # =========================================================

    def mostrar_paso(self, produccion, por_que, accion):
        print("\n========================================")
        print("PASO", self.numero_paso)
        print("========================================")
        print("Entrada actual:", self.sim)

        tope = self.analizador.getnode(self.analizador.ultimo())
        print("Tope de pila:", tope.get_nombre())

        print("Producción / acción usada:")
        print(produccion)

        print("Por qué:")
        print(por_que)

        print("Acción del parser:")
        print(accion)

        print("Pila antes de aplicar:")
        self.mostrar_pila_detallada()

        self.numero_paso += 1

    def mostrar_pila_detallada(self):
        print("----------------------------------------")
        print("PILA DESDE FONDO HASTA TOPE")

        for i, nodo in enumerate(self.analizador.pila):
            marca = ""

            if i == self.analizador.ultimo():
                marca = "  <-- TOPE"

            print(f"{i}: {nodo}{marca}")

        print("----------------------------------------")

    def mostrar_pila_resultante(self):
        print("Pila después de aplicar:")
        self.mostrar_pila_detallada()

    # =========================================================
    # DESPACHADOR
    # =========================================================

    def despachar(self):
        nt = self.analizador.getnode(self.analizador.ultimo())
        nombre = nt.get_nombre()

        # Primero se revisan símbolos de acción.
        match nombre:
            case "resul":
                self.respuesta()
                return

            case "sumVal":
                self.sum_val()
                return

            case "sumInf":
                self.sum_inf()
                return

            case "sumPost":
                self.sum_post()
                return

            case "sumPre":
                self.sum_pre()
                return

            case "resVal":
                self.res_val()
                return

            case "resInf":
                self.res_inf()
                return

            case "resPost":
                self.res_post()
                return

            case "resPre":
                self.res_pre()
                return

            case "mulVal":
                self.mul_val()
                return

            case "mulInf":
                self.mul_inf()
                return

            case "mulPost":
                self.mul_post()
                return

            case "mulPre":
                self.mul_pre()
                return

            case "divVal":
                self.div_val()
                return

            case "divInf":
                self.div_inf()
                return

            case "divPost":
                self.div_post()
                return

            case "divPre":
                self.div_pre()
                return

            case "expVal":
                self.exp_val()
                return

            case "expInf":
                self.exp_inf()
                return

            case "expPost":
                self.exp_post()
                return

            case "expPre":
                self.exp_pre()
                return

            case "parInf":
                self.par_inf()
                return

        # Terminal ) contra entrada ).
        if nombre == ")" and self.sim == ")":
            self.proceso_parentesis_cierre()
            return

        # Tabla de acción/control.
        match self.sim:
            case "i":
                match nombre:
                    case "s":
                        self.proceso1()
                    case "e":
                        self.proceso2()
                    case "t":
                        self.proceso6()
                    case "p":
                        self.proceso10()
                    case "f":
                        self.proceso14()
                    case _:
                        self.rechace(f"Error con entrada i y tope {nombre}")

            case "(":
                match nombre:
                    case "s":
                        self.proceso1()
                    case "e":
                        self.proceso2()
                    case "t":
                        self.proceso6()
                    case "p":
                        self.proceso10()
                    case "f":
                        self.proceso13()
                    case _:
                        self.rechace(f"Error con entrada ( y tope {nombre}")

            case "+":
                match nombre:
                    case "el":
                        self.proceso3()
                    case "tl":
                        self.proceso9()
                    case "pl":
                        self.proceso12()
                    case _:
                        self.rechace(f"Error con entrada + y tope {nombre}")

            case "-":
                match nombre:
                    case "el":
                        self.proceso4()
                    case "tl":
                        self.proceso9()
                    case "pl":
                        self.proceso12()
                    case _:
                        self.rechace(f"Error con entrada - y tope {nombre}")

            case "*":
                match nombre:
                    case "tl":
                        self.proceso7()
                    case "pl":
                        self.proceso12()
                    case _:
                        self.rechace(f"Error con entrada * y tope {nombre}")

            case "/":
                match nombre:
                    case "tl":
                        self.proceso8()
                    case "pl":
                        self.proceso12()
                    case _:
                        self.rechace(f"Error con entrada / y tope {nombre}")

            case "^":
                match nombre:
                    case "pl":
                        self.proceso11()
                    case _:
                        self.rechace(f"Error con entrada ^ y tope {nombre}")

            case ")":
                match nombre:
                    case "el":
                        self.proceso5()
                    case "tl":
                        self.proceso9()
                    case "pl":
                        self.proceso12()
                    case _:
                        self.rechace(f"Error con entrada ) y tope {nombre}")

            case "¬":
                match nombre:
                    case "el":
                        self.proceso5()
                    case "tl":
                        self.proceso9()
                    case "pl":
                        self.proceso12()
                    case _:
                        self.rechace(f"Error con entrada ¬ y tope {nombre}")

            case _:
                self.rechace(f"Símbolo de entrada inesperado: {self.sim}")

    # =========================================================
    # PROCESOS DE LA GRAMÁTICA
    # =========================================================

    def proceso1(self):
        # 1. [S] --> [E] s1,s2,s3,s4 {Respuesta} i1,i2,i3,i4

        self.mostrar_paso(
            "#1: [S] --> [E] s1,s2,s3,s4 {Respuesta} i1,i2,i3,i4",
            "Con entrada i o ( y tope [S], la tabla de control indica aplicar #1.",
            "REEMPLACE [S] por i4,i3,i2,i1,{Respuesta},s4,s3,s2,s1,[E]. RETIENE.",
        )

        u = self.analizador.ultimo()

        self.analizador.remove_nodo(u)

        i4 = NoTerminal("i4", 0, None)
        i3 = NoTerminal("i3", 0, None)
        i2 = NoTerminal("i2", 0, None)
        i1 = NoTerminal("i1", 0, None)
        resul = NoTerminal("resul", 0, None)
        s4 = NoTerminal("s4", 0, None)
        s3 = NoTerminal("s3", 0, None)
        s2 = NoTerminal("s2", 0, None)
        s1 = NoTerminal("s1", 0, None)
        e = NoTerminal("e", 0, None)

        self.analizador.adicionar_nodo(i4)
        self.analizador.adicionar_nodo(i3)
        self.analizador.adicionar_nodo(i2)
        self.analizador.adicionar_nodo(i1)
        self.analizador.adicionar_nodo(resul)
        self.analizador.adicionar_nodo(s4)
        self.analizador.adicionar_nodo(s3)
        self.analizador.adicionar_nodo(s2)
        self.analizador.adicionar_nodo(s1)
        self.analizador.adicionar_nodo(e)

        u = self.analizador.ultimo()

        # Posiciones después de apilar:
        # u     = e
        # u - 1 = s1
        # u - 2 = s2
        # u - 3 = s3
        # u - 4 = s4
        # u - 5 = resul
        # u - 6 = i1
        # u - 7 = i2
        # u - 8 = i3
        # u - 9 = i4
        self.analizador.getnode(u - 1).set_direc(u - 6)
        self.analizador.getnode(u - 2).set_direc(u - 7)
        self.analizador.getnode(u - 3).set_direc(u - 8)
        self.analizador.getnode(u - 4).set_direc(u - 9)

        self.mostrar_pila_resultante()

    def proceso2(self):
        # 2. [E] s1,s2,s3,s4 --> [T] s5,s6,s7,s8 [E-L] i1,i2,i3,i4, s9,s10,s11,s12

        self.mostrar_paso(
            "#2: [E] s1,s2,s3,s4 --> [T] s5,s6,s7,s8 [E-L] i1,i2,i3,i4, s9,s10,s11,s12",
            "Con entrada i o ( y tope [E], la tabla de control indica aplicar #2.",
            "REEMPLACE [E] y sus 4 atributos. RETIENE.",
        )

        u = self.analizador.ultimo()

        nt_s1 = self.analizador.getnode(u - 1)
        nt_s2 = self.analizador.getnode(u - 2)
        nt_s3 = self.analizador.getnode(u - 3)
        nt_s4 = self.analizador.getnode(u - 4)

        dir_s1 = nt_s1.get_direc()
        dir_s2 = nt_s2.get_direc()
        dir_s3 = nt_s3.get_direc()
        dir_s4 = nt_s4.get_direc()

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)
        self.analizador.remove_nodo(u - 4)

        s12 = NoTerminal("s12", 0, None)
        s11 = NoTerminal("s11", 0, None)
        s10 = NoTerminal("s10", 0, None)
        s9 = NoTerminal("s9", 0, None)

        i4 = NoTerminal("i4", 0, None)
        i3 = NoTerminal("i3", 0, None)
        i2 = NoTerminal("i2", 0, None)
        i1 = NoTerminal("i1", 0, None)
        el = NoTerminal("el", 0, None)

        s8 = NoTerminal("s8", 0, None)
        s7 = NoTerminal("s7", 0, None)
        s6 = NoTerminal("s6", 0, None)
        s5 = NoTerminal("s5", 0, None)
        t = NoTerminal("t", 0, None)

        self.analizador.adicionar_nodo(s12)
        self.analizador.adicionar_nodo(s11)
        self.analizador.adicionar_nodo(s10)
        self.analizador.adicionar_nodo(s9)

        self.analizador.adicionar_nodo(i4)
        self.analizador.adicionar_nodo(i3)
        self.analizador.adicionar_nodo(i2)
        self.analizador.adicionar_nodo(i1)
        self.analizador.adicionar_nodo(el)

        self.analizador.adicionar_nodo(s8)
        self.analizador.adicionar_nodo(s7)
        self.analizador.adicionar_nodo(s6)
        self.analizador.adicionar_nodo(s5)
        self.analizador.adicionar_nodo(t)

        u = self.analizador.ultimo()

        # u = t
        # u - 1 = s5, u - 2 = s6, u - 3 = s7, u - 4 = s8
        # u - 5 = el
        # u - 6 = i1, u - 7 = i2, u - 8 = i3, u - 9 = i4
        # u - 10 = s9, u - 11 = s10, u - 12 = s11, u - 13 = s12
        self.analizador.getnode(u - 1).set_direc(u - 6)
        self.analizador.getnode(u - 2).set_direc(u - 7)
        self.analizador.getnode(u - 3).set_direc(u - 8)
        self.analizador.getnode(u - 4).set_direc(u - 9)

        self.analizador.getnode(u - 10).set_direc(dir_s1)
        self.analizador.getnode(u - 11).set_direc(dir_s2)
        self.analizador.getnode(u - 12).set_direc(dir_s3)
        self.analizador.getnode(u - 13).set_direc(dir_s4)

        self.mostrar_pila_resultante()

    def proceso3(self):
        # 3. [E-L] i1,i2,i3,i4, s1,s2,s3,s4
        #    --> + [T] s5,s6,s7,s8 {sumVal} ... {sumPre} ... [E-L] ...

        self.mostrar_paso(
            "#3: [E-L] i1,i2,i3,i4, s1,s2,s3,s4 --> + [T] s5,s6,s7,s8 {sumVal} i9,i10,s9 {sumInf} i11,i12,s10 {sumPost} i13,i14,s11 {sumPre} i15,i16,s12 [E-L] i17,i18,i19,i20, s13,s14,s15,s16",
            "Con entrada + y tope [E-L], la tabla indica que continúa una suma.",
            "REEMPLACE [E-L] y sus atributos. AVANCE.",
        )

        self.reemplazar_lista_con_operacion("sum", "el", "t")
        self.avance()
        self.mostrar_pila_resultante()

    def proceso4(self):
        # 4. [E-L] i1,i2,i3,i4, s1,s2,s3,s4
        #    --> - [T] s5,s6,s7,s8 {resVal} ... {resPre} ... [E-L] ...

        self.mostrar_paso(
            "#4: [E-L] i1,i2,i3,i4, s1,s2,s3,s4 --> - [T] s5,s6,s7,s8 {resVal} i9,i10,s9 {resInf} i11,i12,s10 {resPost} i13,i14,s11 {resPre} i15,i16,s12 [E-L] i17,i18,i19,i20, s13,s14,s15,s16",
            "Con entrada - y tope [E-L], la tabla indica que continúa una resta.",
            "REEMPLACE [E-L] y sus atributos. AVANCE.",
        )

        self.reemplazar_lista_con_operacion("res", "el", "t")
        self.avance()
        self.mostrar_pila_resultante()

    def proceso5(self):
        # 5. [E-L] i1,i2,i3,i4, s1,s2,s3,s4 --> e

        self.mostrar_paso(
            "#5: [E-L] i1,i2,i3,i4, s1,s2,s3,s4 --> e",
            "Con entrada ), o ¬ y tope [E-L], no hay más sumas ni restas.",
            "Copia s1,s2,s3,s4 <-- i1,i2,i3,i4. Luego hace POP. RETIENE.",
        )

        u = self.analizador.ultimo()

        nt_i1 = self.analizador.getnode(u - 1)
        nt_i2 = self.analizador.getnode(u - 2)
        nt_i3 = self.analizador.getnode(u - 3)
        nt_i4 = self.analizador.getnode(u - 4)

        nt_s1 = self.analizador.getnode(u - 5)
        nt_s2 = self.analizador.getnode(u - 6)
        nt_s3 = self.analizador.getnode(u - 7)
        nt_s4 = self.analizador.getnode(u - 8)

        destino_s1 = self.analizador.getnode(nt_s1.get_direc())
        destino_s2 = self.analizador.getnode(nt_s2.get_direc())
        destino_s3 = self.analizador.getnode(nt_s3.get_direc())
        destino_s4 = self.analizador.getnode(nt_s4.get_direc())

        destino_s1.copiar_desde(nt_i1)
        destino_s2.copiar_desde(nt_i2)
        destino_s3.copiar_desde(nt_i3)
        destino_s4.copiar_desde(nt_i4)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)
        self.analizador.remove_nodo(u - 4)
        self.analizador.remove_nodo(u - 5)
        self.analizador.remove_nodo(u - 6)
        self.analizador.remove_nodo(u - 7)
        self.analizador.remove_nodo(u - 8)

        self.mostrar_pila_resultante()

    def proceso6(self):
        # 6. [T] s1,s2,s3,s4 --> [P] s5,s6,s7,s8 [T-L] i1,i2,i3,i4, s9,s10,s11,s12

        self.mostrar_paso(
            "#6: [T] s1,s2,s3,s4 --> [P] s5,s6,s7,s8 [T-L] i1,i2,i3,i4, s9,s10,s11,s12",
            "Con entrada i o ( y tope [T], la tabla de control indica aplicar #6.",
            "REEMPLACE [T] y sus 4 atributos. RETIENE.",
        )

        u = self.analizador.ultimo()

        nt_s1 = self.analizador.getnode(u - 1)
        nt_s2 = self.analizador.getnode(u - 2)
        nt_s3 = self.analizador.getnode(u - 3)
        nt_s4 = self.analizador.getnode(u - 4)

        dir_s1 = nt_s1.get_direc()
        dir_s2 = nt_s2.get_direc()
        dir_s3 = nt_s3.get_direc()
        dir_s4 = nt_s4.get_direc()

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)
        self.analizador.remove_nodo(u - 4)

        s12 = NoTerminal("s12", 0, None)
        s11 = NoTerminal("s11", 0, None)
        s10 = NoTerminal("s10", 0, None)
        s9 = NoTerminal("s9", 0, None)

        i4 = NoTerminal("i4", 0, None)
        i3 = NoTerminal("i3", 0, None)
        i2 = NoTerminal("i2", 0, None)
        i1 = NoTerminal("i1", 0, None)
        tl = NoTerminal("tl", 0, None)

        s8 = NoTerminal("s8", 0, None)
        s7 = NoTerminal("s7", 0, None)
        s6 = NoTerminal("s6", 0, None)
        s5 = NoTerminal("s5", 0, None)
        p = NoTerminal("p", 0, None)

        self.analizador.adicionar_nodo(s12)
        self.analizador.adicionar_nodo(s11)
        self.analizador.adicionar_nodo(s10)
        self.analizador.adicionar_nodo(s9)

        self.analizador.adicionar_nodo(i4)
        self.analizador.adicionar_nodo(i3)
        self.analizador.adicionar_nodo(i2)
        self.analizador.adicionar_nodo(i1)
        self.analizador.adicionar_nodo(tl)

        self.analizador.adicionar_nodo(s8)
        self.analizador.adicionar_nodo(s7)
        self.analizador.adicionar_nodo(s6)
        self.analizador.adicionar_nodo(s5)
        self.analizador.adicionar_nodo(p)

        u = self.analizador.ultimo()

        self.analizador.getnode(u - 1).set_direc(u - 6)
        self.analizador.getnode(u - 2).set_direc(u - 7)
        self.analizador.getnode(u - 3).set_direc(u - 8)
        self.analizador.getnode(u - 4).set_direc(u - 9)

        self.analizador.getnode(u - 10).set_direc(dir_s1)
        self.analizador.getnode(u - 11).set_direc(dir_s2)
        self.analizador.getnode(u - 12).set_direc(dir_s3)
        self.analizador.getnode(u - 13).set_direc(dir_s4)

        self.mostrar_pila_resultante()

    def proceso7(self):
        self.mostrar_paso(
            "#7: [T-L] i1,i2,i3,i4, s1,s2,s3,s4 --> * [P] ... [T-L] ...",
            "Con entrada * y tope [T-L], la tabla indica que continúa una multiplicación.",
            "REEMPLACE [T-L] y sus atributos. AVANCE.",
        )

        self.reemplazar_lista_con_operacion("mul", "tl", "p")
        self.avance()
        self.mostrar_pila_resultante()

    def proceso8(self):
        self.mostrar_paso(
            "#8: [T-L] i1,i2,i3,i4, s1,s2,s3,s4 --> / [P] ... [T-L] ...",
            "Con entrada / y tope [T-L], la tabla indica que continúa una división.",
            "REEMPLACE [T-L] y sus atributos. AVANCE.",
        )

        self.reemplazar_lista_con_operacion("div", "tl", "p")
        self.avance()
        self.mostrar_pila_resultante()

    def proceso9(self):
        self.mostrar_paso(
            "#9: [T-L] i1,i2,i3,i4, s1,s2,s3,s4 --> e",
            "Con entrada +, -, ), o ¬ y tope [T-L], no hay más multiplicaciones ni divisiones.",
            "Copia s1,s2,s3,s4 <-- i1,i2,i3,i4. Luego hace POP. RETIENE.",
        )

        u = self.analizador.ultimo()

        nt_i1 = self.analizador.getnode(u - 1)
        nt_i2 = self.analizador.getnode(u - 2)
        nt_i3 = self.analizador.getnode(u - 3)
        nt_i4 = self.analizador.getnode(u - 4)

        nt_s1 = self.analizador.getnode(u - 5)
        nt_s2 = self.analizador.getnode(u - 6)
        nt_s3 = self.analizador.getnode(u - 7)
        nt_s4 = self.analizador.getnode(u - 8)

        destino_s1 = self.analizador.getnode(nt_s1.get_direc())
        destino_s2 = self.analizador.getnode(nt_s2.get_direc())
        destino_s3 = self.analizador.getnode(nt_s3.get_direc())
        destino_s4 = self.analizador.getnode(nt_s4.get_direc())

        destino_s1.copiar_desde(nt_i1)
        destino_s2.copiar_desde(nt_i2)
        destino_s3.copiar_desde(nt_i3)
        destino_s4.copiar_desde(nt_i4)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)
        self.analizador.remove_nodo(u - 4)
        self.analizador.remove_nodo(u - 5)
        self.analizador.remove_nodo(u - 6)
        self.analizador.remove_nodo(u - 7)
        self.analizador.remove_nodo(u - 8)

        self.mostrar_pila_resultante()

    def proceso10(self):
        # 10. [P] s1,s2,s3,s4 --> [F] s5,s6,s7,s8 [P-L] i1,i2,i3,i4, s9,s10,s11,s12

        self.mostrar_paso(
            "#10: [P] s1,s2,s3,s4 --> [F] s5,s6,s7,s8 [P-L] i1,i2,i3,i4, s9,s10,s11,s12",
            "Con entrada i o ( y tope [P], la tabla de control indica aplicar #10.",
            "REEMPLACE [P] y sus 4 atributos. RETIENE.",
        )

        u = self.analizador.ultimo()

        nt_s1 = self.analizador.getnode(u - 1)
        nt_s2 = self.analizador.getnode(u - 2)
        nt_s3 = self.analizador.getnode(u - 3)
        nt_s4 = self.analizador.getnode(u - 4)

        dir_s1 = nt_s1.get_direc()
        dir_s2 = nt_s2.get_direc()
        dir_s3 = nt_s3.get_direc()
        dir_s4 = nt_s4.get_direc()

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)
        self.analizador.remove_nodo(u - 4)

        s12 = NoTerminal("s12", 0, None)
        s11 = NoTerminal("s11", 0, None)
        s10 = NoTerminal("s10", 0, None)
        s9 = NoTerminal("s9", 0, None)

        i4 = NoTerminal("i4", 0, None)
        i3 = NoTerminal("i3", 0, None)
        i2 = NoTerminal("i2", 0, None)
        i1 = NoTerminal("i1", 0, None)
        pl = NoTerminal("pl", 0, None)

        s8 = NoTerminal("s8", 0, None)
        s7 = NoTerminal("s7", 0, None)
        s6 = NoTerminal("s6", 0, None)
        s5 = NoTerminal("s5", 0, None)
        f = NoTerminal("f", 0, None)

        self.analizador.adicionar_nodo(s12)
        self.analizador.adicionar_nodo(s11)
        self.analizador.adicionar_nodo(s10)
        self.analizador.adicionar_nodo(s9)

        self.analizador.adicionar_nodo(i4)
        self.analizador.adicionar_nodo(i3)
        self.analizador.adicionar_nodo(i2)
        self.analizador.adicionar_nodo(i1)
        self.analizador.adicionar_nodo(pl)

        self.analizador.adicionar_nodo(s8)
        self.analizador.adicionar_nodo(s7)
        self.analizador.adicionar_nodo(s6)
        self.analizador.adicionar_nodo(s5)
        self.analizador.adicionar_nodo(f)

        u = self.analizador.ultimo()

        self.analizador.getnode(u - 1).set_direc(u - 6)
        self.analizador.getnode(u - 2).set_direc(u - 7)
        self.analizador.getnode(u - 3).set_direc(u - 8)
        self.analizador.getnode(u - 4).set_direc(u - 9)

        self.analizador.getnode(u - 10).set_direc(dir_s1)
        self.analizador.getnode(u - 11).set_direc(dir_s2)
        self.analizador.getnode(u - 12).set_direc(dir_s3)
        self.analizador.getnode(u - 13).set_direc(dir_s4)

        self.mostrar_pila_resultante()


    def proceso11(self):
        # 11. [P-L] i1,i2,i3,i4, s1,s2,s3,s4
        #     --> ^ [F] s5,s6,s7,s8
        #         {expVal} i9,i10,s9
        #         {expInf} i11,i12,s10
        #         {expPost} i13,i14,s11
        #         {expPre} i15,i16,s12
        #         [P-L] i17,i18,i19,i20, s13,s14,s15,s16

        self.mostrar_paso(
            "#11: [P-L] i1,i2,i3,i4, s1,s2,s3,s4 --> ^ [F] s5,s6,s7,s8 {expVal} i9,i10,s9 {expInf} i11,i12,s10 {expPost} i13,i14,s11 {expPre} i15,i16,s12 [P-L] i17,i18,i19,i20, s13,s14,s15,s16",
            "Con entrada ^ y tope [P-L], la tabla indica que continúa una potencia.",
            "REEMPLACE [P-L] y sus atributos usando [F] como subexpresión derecha. AVANCE.",
        )

        self.reemplazar_lista_con_operacion("exp", "pl", "f")
        self.avance()
        self.mostrar_pila_resultante()

    def proceso12(self):
        self.mostrar_paso(
            "#12: [P-L] i1,i2,i3,i4, s1,s2,s3,s4 --> e",
            "Con entrada +, -, *, /, ), o ¬ y tope [P-L], no hay más potencias.",
            "Copia s1,s2,s3,s4 <-- i1,i2,i3,i4. Luego hace POP. RETIENE.",
        )

        u = self.analizador.ultimo()

        nt_i1 = self.analizador.getnode(u - 1)
        nt_i2 = self.analizador.getnode(u - 2)
        nt_i3 = self.analizador.getnode(u - 3)
        nt_i4 = self.analizador.getnode(u - 4)

        nt_s1 = self.analizador.getnode(u - 5)
        nt_s2 = self.analizador.getnode(u - 6)
        nt_s3 = self.analizador.getnode(u - 7)
        nt_s4 = self.analizador.getnode(u - 8)

        destino_s1 = self.analizador.getnode(nt_s1.get_direc())
        destino_s2 = self.analizador.getnode(nt_s2.get_direc())
        destino_s3 = self.analizador.getnode(nt_s3.get_direc())
        destino_s4 = self.analizador.getnode(nt_s4.get_direc())

        destino_s1.copiar_desde(nt_i1)
        destino_s2.copiar_desde(nt_i2)
        destino_s3.copiar_desde(nt_i3)
        destino_s4.copiar_desde(nt_i4)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)
        self.analizador.remove_nodo(u - 4)
        self.analizador.remove_nodo(u - 5)
        self.analizador.remove_nodo(u - 6)
        self.analizador.remove_nodo(u - 7)
        self.analizador.remove_nodo(u - 8)

        self.mostrar_pila_resultante()

    def proceso13(self):
        # 13. [F] s1,s2,s3,s4 --> ( [E] s5,s6,s7,s8 {parInf} i1,s9 )

        self.mostrar_paso(
            "#13: [F] s1,s2,s3,s4 --> ( [E] s5,s6,s7,s8 {parInf} i1,s9 )",
            "Con entrada ( y tope [F], se reconoce una expresión entre paréntesis.",
            "REEMPLACE [F] y sus atributos. AVANCE.",
        )

        u = self.analizador.ultimo()

        nt_s1 = self.analizador.getnode(u - 1)
        nt_s2 = self.analizador.getnode(u - 2)
        nt_s3 = self.analizador.getnode(u - 3)
        nt_s4 = self.analizador.getnode(u - 4)

        dir_s1 = nt_s1.get_direc()
        dir_s2 = nt_s2.get_direc()
        dir_s3 = nt_s3.get_direc()
        dir_s4 = nt_s4.get_direc()

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)
        self.analizador.remove_nodo(u - 4)

        par_derecho = NoTerminal(")", 0, None)

        s9 = NoTerminal("s9", 0, None)
        i1 = NoTerminal("i1", 0, None)
        par_inf = NoTerminal("parInf", 0, None)

        s8 = NoTerminal("s8", 0, None)
        s7 = NoTerminal("s7", 0, None)
        s6 = NoTerminal("s6", 0, None)
        s5 = NoTerminal("s5", 0, None)
        e = NoTerminal("e", 0, None)

        self.analizador.adicionar_nodo(par_derecho)

        self.analizador.adicionar_nodo(s9)
        self.analizador.adicionar_nodo(i1)
        self.analizador.adicionar_nodo(par_inf)

        self.analizador.adicionar_nodo(s8)
        self.analizador.adicionar_nodo(s7)
        self.analizador.adicionar_nodo(s6)
        self.analizador.adicionar_nodo(s5)
        self.analizador.adicionar_nodo(e)

        u = self.analizador.ultimo()

        # u = e
        # u - 1 = s5, u - 2 = s6, u - 3 = s7, u - 4 = s8
        # u - 5 = parInf
        # u - 6 = i1
        # u - 7 = s9
        self.analizador.getnode(u - 1).set_direc(dir_s1)
        self.analizador.getnode(u - 2).set_direc(u - 6)
        self.analizador.getnode(u - 3).set_direc(dir_s3)
        self.analizador.getnode(u - 4).set_direc(dir_s4)

        self.analizador.getnode(u - 7).set_direc(dir_s2)

        self.avance()
        self.mostrar_pila_resultante()

    def proceso14(self):
        # 14. [F] s1,s2,s3,s4 --> I

        self.mostrar_paso(
            "#14: [F] s1,s2,s3,s4 --> I",
            "Con entrada i y tope [F], se reconoce un número.",
            "Asigna valor, infija, postfija y prefija en celdas separadas. AVANCE.",
        )

        u = self.analizador.ultimo()

        nt_s1 = self.analizador.getnode(u - 1)
        nt_s2 = self.analizador.getnode(u - 2)
        nt_s3 = self.analizador.getnode(u - 3)
        nt_s4 = self.analizador.getnode(u - 4)

        elemento = self.lex1.dar_elemento(self.indice)
        lexema = elemento.dar_lexema()

        destino_s1 = self.analizador.getnode(nt_s1.get_direc())
        destino_s2 = self.analizador.getnode(nt_s2.get_direc())
        destino_s3 = self.analizador.getnode(nt_s3.get_direc())
        destino_s4 = self.analizador.getnode(nt_s4.get_direc())

        destino_s1.set_valor(elemento.dar_valor())
        destino_s2.set_valor(lexema)
        destino_s3.set_valor(lexema)
        destino_s4.set_valor(lexema)

        print("Valor del I =", elemento.dar_valor())

        self.avance()

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)
        self.analizador.remove_nodo(u - 4)

        self.mostrar_pila_resultante()

    def proceso_parentesis_cierre(self):
        self.mostrar_paso(
            "Terminal )",
            "Con entrada ) y tope ), el terminal de la pila coincide con el símbolo de entrada.",
            "POP del paréntesis derecho. AVANCE.",
        )

        u = self.analizador.ultimo()

        self.avance()
        self.analizador.remove_nodo(u)

        self.mostrar_pila_resultante()

    # =========================================================
    # REEMPLAZO PARA PRODUCCIONES CON OPERADOR
    # =========================================================

    def reemplazar_lista_con_operacion(
        self, simbolo_accion, nombre_lista, nombre_subexpresion
    ):
        """
        Reemplaza una lista acumuladora como:

        [E-L] i1,i2,i3,i4, s1,s2,s3,s4
        [T-L] i1,i2,i3,i4, s1,s2,s3,s4
        [P-L] i1,i2,i3,i4, s1,s2,s3,s4

        por la forma larga con:
        - subexpresión derecha
        - cuatro símbolos de acción
        - nueva lista acumuladora

        simbolo_accion:
        - "sum"
        - "res"
        - "mul"
        - "div"
        - "exp"

        nombre_lista:
        - "el"
        - "tl"
        - "pl"

        nombre_subexpresion:
        - "t"
        - "p"
        - "f"
        """

        u = self.analizador.ultimo()

        # =====================================================
        # 1. Tomar atributos heredados y sintetizados actuales
        # =====================================================

        nt_i1 = self.analizador.getnode(u - 1)
        nt_i2 = self.analizador.getnode(u - 2)
        nt_i3 = self.analizador.getnode(u - 3)
        nt_i4 = self.analizador.getnode(u - 4)

        nt_s1 = self.analizador.getnode(u - 5)
        nt_s2 = self.analizador.getnode(u - 6)
        nt_s3 = self.analizador.getnode(u - 7)
        nt_s4 = self.analizador.getnode(u - 8)

        # Guardamos los valores heredados actuales.
        valor_izq = nt_i1.get_valor()
        inf_izq = nt_i2.get_valor()
        post_izq = nt_i3.get_valor()
        pre_izq = nt_i4.get_valor()

        # Guardamos las direcciones donde deben terminar los sintetizados.
        dir_s1 = nt_s1.get_direc()
        dir_s2 = nt_s2.get_direc()
        dir_s3 = nt_s3.get_direc()
        dir_s4 = nt_s4.get_direc()

        # =====================================================
        # 2. Eliminar la lista actual y sus 8 atributos
        # =====================================================

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)
        self.analizador.remove_nodo(u - 4)
        self.analizador.remove_nodo(u - 5)
        self.analizador.remove_nodo(u - 6)
        self.analizador.remove_nodo(u - 7)
        self.analizador.remove_nodo(u - 8)

        # =====================================================
        # 3. Crear nodos de la parte derecha de la producción
        # =====================================================

        # Atributos sintetizados finales de la nueva lista.
        s16 = NoTerminal("s16", 0, None)
        s15 = NoTerminal("s15", 0, None)
        s14 = NoTerminal("s14", 0, None)
        s13 = NoTerminal("s13", 0, None)

        # Atributos heredados de la nueva lista.
        i20 = NoTerminal("i20", 0, None)
        i19 = NoTerminal("i19", 0, None)
        i18 = NoTerminal("i18", 0, None)
        i17 = NoTerminal("i17", 0, None)

        lista = NoTerminal(nombre_lista, 0, None)

        # Acción para prefija.
        s12 = NoTerminal("s12", 0, None)
        i16 = NoTerminal("i16", 0, None)
        i15 = NoTerminal("i15", 0, None)
        accion_pre = NoTerminal(simbolo_accion + "Pre", 0, None)

        # Acción para postfija.
        s11 = NoTerminal("s11", 0, None)
        i14 = NoTerminal("i14", 0, None)
        i13 = NoTerminal("i13", 0, None)
        accion_post = NoTerminal(simbolo_accion + "Post", 0, None)

        # Acción para infija.
        s10 = NoTerminal("s10", 0, None)
        i12 = NoTerminal("i12", 0, None)
        i11 = NoTerminal("i11", 0, None)
        accion_inf = NoTerminal(simbolo_accion + "Inf", 0, None)

        # Acción para valor numérico.
        s9 = NoTerminal("s9", 0, None)
        i10 = NoTerminal("i10", 0, None)
        i9 = NoTerminal("i9", 0, None)
        accion_val = NoTerminal(simbolo_accion + "Val", 0, None)

        # Subexpresión derecha.
        s8 = NoTerminal("s8", 0, None)
        s7 = NoTerminal("s7", 0, None)
        s6 = NoTerminal("s6", 0, None)
        s5 = NoTerminal("s5", 0, None)
        sub = NoTerminal(nombre_subexpresion, 0, None)

        # =====================================================
        # 4. Apilar en orden inverso para que sub quede arriba
        # =====================================================

        self.analizador.adicionar_nodo(s16)
        self.analizador.adicionar_nodo(s15)
        self.analizador.adicionar_nodo(s14)
        self.analizador.adicionar_nodo(s13)

        self.analizador.adicionar_nodo(i20)
        self.analizador.adicionar_nodo(i19)
        self.analizador.adicionar_nodo(i18)
        self.analizador.adicionar_nodo(i17)
        self.analizador.adicionar_nodo(lista)

        self.analizador.adicionar_nodo(s12)
        self.analizador.adicionar_nodo(i16)
        self.analizador.adicionar_nodo(i15)
        self.analizador.adicionar_nodo(accion_pre)

        self.analizador.adicionar_nodo(s11)
        self.analizador.adicionar_nodo(i14)
        self.analizador.adicionar_nodo(i13)
        self.analizador.adicionar_nodo(accion_post)

        self.analizador.adicionar_nodo(s10)
        self.analizador.adicionar_nodo(i12)
        self.analizador.adicionar_nodo(i11)
        self.analizador.adicionar_nodo(accion_inf)

        self.analizador.adicionar_nodo(s9)
        self.analizador.adicionar_nodo(i10)
        self.analizador.adicionar_nodo(i9)
        self.analizador.adicionar_nodo(accion_val)

        self.analizador.adicionar_nodo(s8)
        self.analizador.adicionar_nodo(s7)
        self.analizador.adicionar_nodo(s6)
        self.analizador.adicionar_nodo(s5)
        self.analizador.adicionar_nodo(sub)

        # =====================================================
        # 5. Ajustar valores y direcciones
        # =====================================================

        u = self.analizador.ultimo()

        # Posiciones después de apilar:
        #
        # u      = sub
        # u - 1  = s5
        # u - 2  = s6
        # u - 3  = s7
        # u - 4  = s8
        #
        # u - 5  = accion_val
        # u - 6  = i9
        # u - 7  = i10
        # u - 8  = s9
        #
        # u - 9  = accion_inf
        # u - 10 = i11
        # u - 11 = i12
        # u - 12 = s10
        #
        # u - 13 = accion_post
        # u - 14 = i13
        # u - 15 = i14
        # u - 16 = s11
        #
        # u - 17 = accion_pre
        # u - 18 = i15
        # u - 19 = i16
        # u - 20 = s12
        #
        # u - 21 = lista
        # u - 22 = i17
        # u - 23 = i18
        # u - 24 = i19
        # u - 25 = i20
        #
        # u - 26 = s13
        # u - 27 = s14
        # u - 28 = s15
        # u - 29 = s16

        # Los heredados izquierdos vienen del acumulado anterior.
        self.analizador.getnode(u - 6).set_valor(valor_izq)  # i9
        self.analizador.getnode(u - 10).set_valor(inf_izq)  # i11
        self.analizador.getnode(u - 14).set_valor(post_izq)  # i13
        self.analizador.getnode(u - 18).set_valor(pre_izq)  # i15

        # Los sintetizados de la subexpresión derecha van a los heredados derechos.
        self.analizador.getnode(u - 1).set_direc(u - 7)  # s5 --> i10
        self.analizador.getnode(u - 2).set_direc(u - 11)  # s6 --> i12
        self.analizador.getnode(u - 3).set_direc(u - 15)  # s7 --> i14
        self.analizador.getnode(u - 4).set_direc(u - 19)  # s8 --> i16

        # Resultados de las acciones pasan a los heredados de la siguiente lista.
        self.analizador.getnode(u - 8).set_direc(u - 22)  # s9 --> i17
        self.analizador.getnode(u - 12).set_direc(u - 23)  # s10 --> i18
        self.analizador.getnode(u - 16).set_direc(u - 24)  # s11 --> i19
        self.analizador.getnode(u - 20).set_direc(u - 25)  # s12 --> i20

        # Sintetizados finales de la lista nueva van a los destinos originales.
        self.analizador.getnode(u - 26).set_direc(dir_s1)  # s13 --> s1 original
        self.analizador.getnode(u - 27).set_direc(dir_s2)  # s14 --> s2 original
        self.analizador.getnode(u - 28).set_direc(dir_s3)  # s15 --> s3 original
        self.analizador.getnode(u - 29).set_direc(dir_s4)  # s16 --> s4 original

    # =========================================================
    # SÍMBOLOS DE ACCIÓN
    # =========================================================

    def sum_val(self):
        self.mostrar_paso(
            "{sumVal}: s9 <-- i9 + i10",
            "El tope de pila es {sumVal}; ya están disponibles i9 e i10.",
            "Calcula el valor de la suma. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i9 = self.analizador.getnode(u - 1)
        i10 = self.analizador.getnode(u - 2)
        s9 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s9.get_direc())
        destino.set_valor(i9.get_valor() + i10.get_valor())

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def sum_inf(self):
        self.mostrar_paso(
            "{sumInf}: s10 <-- '(' + i11 + '+' + i12 + ')'",
            "El tope de pila es {sumInf}; ya están disponibles i11 e i12.",
            "Calcula la infija de la suma. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i11 = self.analizador.getnode(u - 1)
        i12 = self.analizador.getnode(u - 2)
        s10 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s10.get_direc())
        destino.set_valor("(" + i11.get_valor() + "+" + i12.get_valor() + ")")

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def sum_post(self):
        self.mostrar_paso(
            "{sumPost}: s11 <-- i13 + ' ' + i14 + ' +'",
            "El tope de pila es {sumPost}; ya están disponibles i13 e i14.",
            "Calcula la postfija de la suma. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i13 = self.analizador.getnode(u - 1)
        i14 = self.analizador.getnode(u - 2)
        s11 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s11.get_direc())
        destino.set_valor(i13.get_valor() + " " + i14.get_valor() + " +")

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def sum_pre(self):
        self.mostrar_paso(
            "{sumPre}: s12 <-- '+ ' + i15 + ' ' + i16",
            "El tope de pila es {sumPre}; ya están disponibles i15 e i16.",
            "Calcula la prefija de la suma. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i15 = self.analizador.getnode(u - 1)
        i16 = self.analizador.getnode(u - 2)
        s12 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s12.get_direc())
        destino.set_valor("+ " + i15.get_valor() + " " + i16.get_valor())

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def res_val(self):
        self.mostrar_paso(
            "{resVal}: s9 <-- i9 - i10",
            "El tope de pila es {resVal}; ya están disponibles i9 e i10.",
            "Calcula el valor de la resta. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i9 = self.analizador.getnode(u - 1)
        i10 = self.analizador.getnode(u - 2)
        s9 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s9.get_direc())
        destino.set_valor(i9.get_valor() - i10.get_valor())

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def res_inf(self):
        self.mostrar_paso(
            "{resInf}: s10 <-- '(' + i11 + '-' + i12 + ')'",
            "El tope de pila es {resInf}; ya están disponibles i11 e i12.",
            "Calcula la infija de la resta. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i11 = self.analizador.getnode(u - 1)
        i12 = self.analizador.getnode(u - 2)
        s10 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s10.get_direc())
        destino.set_valor("(" + i11.get_valor() + "-" + i12.get_valor() + ")")

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def res_post(self):
        self.mostrar_paso(
            "{resPost}: s11 <-- i13 + ' ' + i14 + ' -'",
            "El tope de pila es {resPost}; ya están disponibles i13 e i14.",
            "Calcula la postfija de la resta. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i13 = self.analizador.getnode(u - 1)
        i14 = self.analizador.getnode(u - 2)
        s11 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s11.get_direc())
        destino.set_valor(i13.get_valor() + " " + i14.get_valor() + " -")

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def res_pre(self):
        self.mostrar_paso(
            "{resPre}: s12 <-- '- ' + i15 + ' ' + i16",
            "El tope de pila es {resPre}; ya están disponibles i15 e i16.",
            "Calcula la prefija de la resta. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i15 = self.analizador.getnode(u - 1)
        i16 = self.analizador.getnode(u - 2)
        s12 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s12.get_direc())
        destino.set_valor("- " + i15.get_valor() + " " + i16.get_valor())

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def mul_val(self):
        self.mostrar_paso(
            "{mulVal}: s9 <-- i9 * i10",
            "El tope de pila es {mulVal}; ya están disponibles i9 e i10.",
            "Calcula el valor de la multiplicación. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i9 = self.analizador.getnode(u - 1)
        i10 = self.analizador.getnode(u - 2)
        s9 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s9.get_direc())
        destino.set_valor(i9.get_valor() * i10.get_valor())

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def mul_inf(self):
        self.mostrar_paso(
            "{mulInf}: s10 <-- '(' + i11 + '*' + i12 + ')'",
            "El tope de pila es {mulInf}; ya están disponibles i11 e i12.",
            "Calcula la infija de la multiplicación. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i11 = self.analizador.getnode(u - 1)
        i12 = self.analizador.getnode(u - 2)
        s10 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s10.get_direc())
        destino.set_valor("(" + i11.get_valor() + "*" + i12.get_valor() + ")")

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def mul_post(self):
        self.mostrar_paso(
            "{mulPost}: s11 <-- i13 + ' ' + i14 + ' *'",
            "El tope de pila es {mulPost}; ya están disponibles i13 e i14.",
            "Calcula la postfija de la multiplicación. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i13 = self.analizador.getnode(u - 1)
        i14 = self.analizador.getnode(u - 2)
        s11 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s11.get_direc())
        destino.set_valor(i13.get_valor() + " " + i14.get_valor() + " *")

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def mul_pre(self):
        self.mostrar_paso(
            "{mulPre}: s12 <-- '* ' + i15 + ' ' + i16",
            "El tope de pila es {mulPre}; ya están disponibles i15 e i16.",
            "Calcula la prefija de la multiplicación. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i15 = self.analizador.getnode(u - 1)
        i16 = self.analizador.getnode(u - 2)
        s12 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s12.get_direc())
        destino.set_valor("* " + i15.get_valor() + " " + i16.get_valor())

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def div_val(self):
        self.mostrar_paso(
            "{divVal}: s9 <-- i9 / i10",
            "El tope de pila es {divVal}; ya están disponibles i9 e i10.",
            "Calcula el valor de la división. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i9 = self.analizador.getnode(u - 1)
        i10 = self.analizador.getnode(u - 2)
        s9 = self.analizador.getnode(u - 3)

        if i10.get_valor() == 0:
            self.rechace("Error en {divVal}: división entre cero")

        destino = self.analizador.getnode(s9.get_direc())
        destino.set_valor(i9.get_valor() / i10.get_valor())

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def div_inf(self):
        self.mostrar_paso(
            "{divInf}: s10 <-- '(' + i11 + '/' + i12 + ')'",
            "El tope de pila es {divInf}; ya están disponibles i11 e i12.",
            "Calcula la infija de la división. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i11 = self.analizador.getnode(u - 1)
        i12 = self.analizador.getnode(u - 2)
        s10 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s10.get_direc())
        destino.set_valor("(" + i11.get_valor() + "/" + i12.get_valor() + ")")

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def div_post(self):
        self.mostrar_paso(
            "{divPost}: s11 <-- i13 + ' ' + i14 + ' /'",
            "El tope de pila es {divPost}; ya están disponibles i13 e i14.",
            "Calcula la postfija de la división. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i13 = self.analizador.getnode(u - 1)
        i14 = self.analizador.getnode(u - 2)
        s11 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s11.get_direc())
        destino.set_valor(i13.get_valor() + " " + i14.get_valor() + " /")

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def div_pre(self):
        self.mostrar_paso(
            "{divPre}: s12 <-- '/ ' + i15 + ' ' + i16",
            "El tope de pila es {divPre}; ya están disponibles i15 e i16.",
            "Calcula la prefija de la división. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i15 = self.analizador.getnode(u - 1)
        i16 = self.analizador.getnode(u - 2)
        s12 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s12.get_direc())
        destino.set_valor("/ " + i15.get_valor() + " " + i16.get_valor())

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def exp_val(self):
        self.mostrar_paso(
            "{expVal}: s9 <-- i9 ^ i10",
            "El tope de pila es {expVal}; ya están disponibles i9 e i10.",
            "Calcula el valor de la potencia. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i9 = self.analizador.getnode(u - 1)
        i10 = self.analizador.getnode(u - 2)
        s9 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s9.get_direc())
        destino.set_valor(i9.get_valor() ** i10.get_valor())

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def exp_inf(self):
        self.mostrar_paso(
            "{expInf}: s10 <-- '(' + i11 + '^' + i12 + ')'",
            "El tope de pila es {expInf}; ya están disponibles i11 e i12.",
            "Calcula la infija de la potencia. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i11 = self.analizador.getnode(u - 1)
        i12 = self.analizador.getnode(u - 2)
        s10 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s10.get_direc())
        destino.set_valor("(" + i11.get_valor() + "^" + i12.get_valor() + ")")

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def exp_post(self):
        self.mostrar_paso(
            "{expPost}: s11 <-- i13 + ' ' + i14 + ' ^'",
            "El tope de pila es {expPost}; ya están disponibles i13 e i14.",
            "Calcula la postfija de la potencia. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i13 = self.analizador.getnode(u - 1)
        i14 = self.analizador.getnode(u - 2)
        s11 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s11.get_direc())
        destino.set_valor(i13.get_valor() + " " + i14.get_valor() + " ^")

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def exp_pre(self):
        self.mostrar_paso(
            "{expPre}: s12 <-- '^ ' + i15 + ' ' + i16",
            "El tope de pila es {expPre}; ya están disponibles i15 e i16.",
            "Calcula la prefija de la potencia. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i15 = self.analizador.getnode(u - 1)
        i16 = self.analizador.getnode(u - 2)
        s12 = self.analizador.getnode(u - 3)

        destino = self.analizador.getnode(s12.get_direc())
        destino.set_valor("^ " + i15.get_valor() + " " + i16.get_valor())

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def par_inf(self):
        self.mostrar_paso(
            "{parInf}: s9 <-- '(' + i1 + ')'",
            "El tope de pila es {parInf}; ya está disponible la infija interna en i1.",
            "Calcula la infija con paréntesis. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i1 = self.analizador.getnode(u - 1)
        s9 = self.analizador.getnode(u - 2)

        destino = self.analizador.getnode(s9.get_direc())
        destino.set_valor("(" + i1.get_valor() + ")")

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)

        self.mostrar_pila_resultante()

    def respuesta(self):
        self.mostrar_paso(
            "{Respuesta}: mostrar resultado final",
            "El tope de pila es {Respuesta}; ya se calculó la expresión completa.",
            "Muestra valor, infija, postfija y prefija. Luego hace POP. RETIENE.",
        )

        u = self.analizador.ultimo()

        i1 = self.analizador.getnode(u - 1)
        i2 = self.analizador.getnode(u - 2)
        i3 = self.analizador.getnode(u - 3)
        i4 = self.analizador.getnode(u - 4)

        print("\nResultado =", i1.get_valor())
        print("Infija =", i2.get_valor())
        print("Postfija =", i3.get_valor())
        print("Prefija =", i4.get_valor())

        self.resultado_final = {
            "valor": i1.get_valor(),
            "infija": i2.get_valor(),
            "postfija": i3.get_valor(),
            "prefija": i4.get_valor(),
        }

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)
        self.analizador.remove_nodo(u - 4)

        self.mostrar_pila_resultante()

    # =========================================================
    # ANÁLISIS LÉXICO
    # =========================================================

    def analisis_lexico(self):
        cadena = self.cadena_original.replace(" ", "")

        if not cadena.endswith("¬"):
            cadena += "¬"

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

                    self.lex1.adicionar_elemento(
                        Elemento("i", valor, indice, numero_normalizado)
                    )

                    indice += 1
                else:
                    self.rechace(f"Número inválido: {numero}")

            else:
                if simbolo not in "+-*/^()":
                    self.rechace(f"Símbolo no permitido: {simbolo}")

                self.lex1.adicionar_elemento(Elemento(simbolo, 0, indice, simbolo))

                indice += 1
                i += 1

        self.lex1.adicionar_elemento(Elemento("¬", 0, indice, "¬"))
        self.lex1.mostrar_lexico()

    def determinar_numero(self, numero):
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

        return valido and (estado == 2 or estado == 4)

    # =========================================================
    # AVANCE Y RECHAZO
    # =========================================================

    def avance(self):
        self.indice += 1

        if self.indice < self.lex1.dar_tamaño_cadena():
            self.sim = self.lex1.dar_elemento(self.indice).dar_tipo()
            self.cadavance += self.sim
            print("Cadena procesada", self.cadavance)

    def rechace(self, mensaje):
        raise SyntaxError(mensaje)
