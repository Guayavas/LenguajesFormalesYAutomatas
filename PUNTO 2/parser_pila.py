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
        v = NoTerminal("v", 0, 0)
        s = NoTerminal("s", 0, 0)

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
        # Mira símbolo de entrada y tope de pila.
        nt = self.analizador.getnode(self.analizador.ultimo())
        nombre = nt.get_nombre()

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
                    case "sum":
                        self.suma()
                    case "res":
                        self.resta()
                    case "mul":
                        self.mul()
                    case "div":
                        self.div()
                    case "exp":
                        self.exp()
                    case "resul":
                        self.respuesta()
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
                    case "sum":
                        self.suma()
                    case "res":
                        self.resta()
                    case "mul":
                        self.mul()
                    case "div":
                        self.div()
                    case "exp":
                        self.exp()
                    case "resul":
                        self.respuesta()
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
                    case "sum":
                        self.suma()
                    case "res":
                        self.resta()
                    case "mul":
                        self.mul()
                    case "div":
                        self.div()
                    case "exp":
                        self.exp()
                    case "resul":
                        self.respuesta()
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
                    case "sum":
                        self.suma()
                    case "res":
                        self.resta()
                    case "mul":
                        self.mul()
                    case "div":
                        self.div()
                    case "exp":
                        self.exp()
                    case "resul":
                        self.respuesta()
                    case _:
                        self.rechace(f"Error con entrada - y tope {nombre}")

            case "*":
                match nombre:
                    case "tl":
                        self.proceso7()
                    case "pl":
                        self.proceso12()
                    case "sum":
                        self.suma()
                    case "res":
                        self.resta()
                    case "mul":
                        self.mul()
                    case "div":
                        self.div()
                    case "exp":
                        self.exp()
                    case "resul":
                        self.respuesta()
                    case _:
                        self.rechace(f"Error con entrada * y tope {nombre}")

            case "/":
                match nombre:
                    case "tl":
                        self.proceso8()
                    case "pl":
                        self.proceso12()
                    case "sum":
                        self.suma()
                    case "res":
                        self.resta()
                    case "mul":
                        self.mul()
                    case "div":
                        self.div()
                    case "exp":
                        self.exp()
                    case "resul":
                        self.respuesta()
                    case _:
                        self.rechace(f"Error con entrada / y tope {nombre}")

            case "^":
                match nombre:
                    case "pl":
                        self.proceso11()
                    case "sum":
                        self.suma()
                    case "res":
                        self.resta()
                    case "mul":
                        self.mul()
                    case "div":
                        self.div()
                    case "exp":
                        self.exp()
                    case "resul":
                        self.respuesta()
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
                    case ")":
                        self.proceso_parentesis_cierre()
                    case "sum":
                        self.suma()
                    case "res":
                        self.resta()
                    case "mul":
                        self.mul()
                    case "div":
                        self.div()
                    case "exp":
                        self.exp()
                    case "resul":
                        self.respuesta()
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
                    case "sum":
                        self.suma()
                    case "res":
                        self.resta()
                    case "mul":
                        self.mul()
                    case "div":
                        self.div()
                    case "exp":
                        self.exp()
                    case "resul":
                        self.respuesta()
                    case _:
                        self.rechace(f"Error con entrada ¬ y tope {nombre}")

            case _:
                self.rechace(f"Símbolo de entrada inesperado: {self.sim}")

    # =========================================================
    # PROCESOS DE LA GRAMÁTICA
    # =========================================================

    def proceso1(self):
        # 1. [S] --> [E] s1 {respuesta} i1
        # i1 <-- s1

        self.mostrar_paso(
            "#1: [S] --> [E] s1 {respuesta} i1",
            "Con entrada i o ( y tope [S], la tabla de control indica aplicar #1.",
            "REEMPLACE [S] por i1, {respuesta}, s1, [E]. RETIENE.",
        )

        u = self.analizador.ultimo()

        i1 = NoTerminal("i1", 0, 0)
        resul = NoTerminal("resul", 0, 0)
        s1 = NoTerminal("s1", u, 0)
        e = NoTerminal("e", 0, 0)

        self.analizador.remove_nodo(u)

        self.analizador.adicionar_nodo(i1)
        self.analizador.adicionar_nodo(resul)
        self.analizador.adicionar_nodo(s1)
        self.analizador.adicionar_nodo(e)

        self.mostrar_pila_resultante()

    def proceso2(self):
        # 2. [E] s1 --> [T] s2 [E-L] i1,s3
        # i1 <-- s2
        # s1 <-- s3

        self.mostrar_paso(
            "#2: [E] s1 --> [T] s2 [E-L] i1,s3",
            "Con entrada i o ( y tope [E], la tabla de control indica aplicar #2.",
            "REEMPLACE [E] y su atributo s1 por s3, i1, [E-L], s2, [T]. RETIENE.",
        )

        u = self.analizador.ultimo()
        nt_s1 = self.analizador.getnode(u - 1)

        s3 = NoTerminal("s3", nt_s1.get_direc(), 0)
        i1 = NoTerminal("i1", 0, 0)
        el = NoTerminal("el", 0, 0)
        s2 = NoTerminal("s2", u, 0)
        t = NoTerminal("t", 0, 0)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)

        self.analizador.adicionar_nodo(s3)
        self.analizador.adicionar_nodo(i1)
        self.analizador.adicionar_nodo(el)
        self.analizador.adicionar_nodo(s2)
        self.analizador.adicionar_nodo(t)

        self.mostrar_pila_resultante()

    def proceso3(self):
        # 3. [E-L] i1,s1 --> + [T] s2 {suma} i2,i3,s3 [E-L] i4,s4

        self.mostrar_paso(
            "#3: [E-L] i1,s1 --> + [T] s2 {suma} i2,i3,s3 [E-L] i4,s4",
            "Con entrada + y tope [E-L], la tabla indica que continúa una suma.",
            "REEMPLACE [E-L], i1 y s1 por s4, i4, [E-L], s3, i3, i2, {suma}, s2, [T]. AVANCE.",
        )

        u = self.analizador.ultimo()

        nt_i1 = self.analizador.getnode(u - 1)
        nt_s1 = self.analizador.getnode(u - 2)

        s4 = NoTerminal("s4", nt_s1.get_direc(), 0)
        i4 = NoTerminal("i4", 0, 0)
        el = NoTerminal("el", 0, 0)

        s3 = NoTerminal("s3", u - 1, 0)

        i3 = NoTerminal("i3", 0, 0)
        i2 = NoTerminal("i2", 0, 0)
        i2.copiar_desde(nt_i1)

        sum_nodo = NoTerminal("sum", 0, 0)

        s2 = NoTerminal("s2", u + 2, 0)
        t = NoTerminal("t", 0, 0)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)

        self.analizador.adicionar_nodo(s4)
        self.analizador.adicionar_nodo(i4)
        self.analizador.adicionar_nodo(el)
        self.analizador.adicionar_nodo(s3)
        self.analizador.adicionar_nodo(i3)
        self.analizador.adicionar_nodo(i2)
        self.analizador.adicionar_nodo(sum_nodo)
        self.analizador.adicionar_nodo(s2)
        self.analizador.adicionar_nodo(t)

        self.avance()
        self.mostrar_pila_resultante()

    def proceso4(self):
        # 4. [E-L] i1,s1 --> - [T] s2 {resta} i2,i3,s3 [E-L] i4,s4

        self.mostrar_paso(
            "#4: [E-L] i1,s1 --> - [T] s2 {resta} i2,i3,s3 [E-L] i4,s4",
            "Con entrada - y tope [E-L], la tabla indica que continúa una resta.",
            "REEMPLACE [E-L], i1 y s1 por s4, i4, [E-L], s3, i3, i2, {resta}, s2, [T]. AVANCE.",
        )

        u = self.analizador.ultimo()

        nt_i1 = self.analizador.getnode(u - 1)
        nt_s1 = self.analizador.getnode(u - 2)

        s4 = NoTerminal("s4", nt_s1.get_direc(), 0)
        i4 = NoTerminal("i4", 0, 0)
        el = NoTerminal("el", 0, 0)

        s3 = NoTerminal("s3", u - 1, 0)

        i3 = NoTerminal("i3", 0, 0)
        i2 = NoTerminal("i2", 0, 0)
        i2.copiar_desde(nt_i1)

        res_nodo = NoTerminal("res", 0, 0)

        s2 = NoTerminal("s2", u + 2, 0)
        t = NoTerminal("t", 0, 0)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)

        self.analizador.adicionar_nodo(s4)
        self.analizador.adicionar_nodo(i4)
        self.analizador.adicionar_nodo(el)
        self.analizador.adicionar_nodo(s3)
        self.analizador.adicionar_nodo(i3)
        self.analizador.adicionar_nodo(i2)
        self.analizador.adicionar_nodo(res_nodo)
        self.analizador.adicionar_nodo(s2)
        self.analizador.adicionar_nodo(t)

        self.avance()
        self.mostrar_pila_resultante()

    def proceso5(self):
        # 5. [E-L] i1,s1 --> e
        # s1 <-- i1

        self.mostrar_paso(
            "#5: [E-L] i1,s1 --> e",
            "Con entrada ), o ¬ y tope [E-L], no hay más sumas ni restas.",
            "Copia s1 <-- i1. Luego hace POP de [E-L], i1 y s1. RETIENE.",
        )

        u = self.analizador.ultimo()

        nt_i1 = self.analizador.getnode(u - 1)
        nt_s1 = self.analizador.getnode(u - 2)

        destino = self.analizador.getnode(nt_s1.get_direc())
        destino.copiar_desde(nt_i1)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)

        self.mostrar_pila_resultante()

    def proceso6(self):
        # 6. [T] s1 --> [P] s2 [T-L] i1,s3

        self.mostrar_paso(
            "#6: [T] s1 --> [P] s2 [T-L] i1,s3",
            "Con entrada i o ( y tope [T], la tabla de control indica aplicar #6.",
            "REEMPLACE [T] y su atributo s1 por s3, i1, [T-L], s2, [P]. RETIENE.",
        )

        u = self.analizador.ultimo()
        nt_s1 = self.analizador.getnode(u - 1)

        s3 = NoTerminal("s3", nt_s1.get_direc(), 0)
        i1 = NoTerminal("i1", 0, 0)
        tl = NoTerminal("tl", 0, 0)
        s2 = NoTerminal("s2", u, 0)
        p = NoTerminal("p", 0, 0)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)

        self.analizador.adicionar_nodo(s3)
        self.analizador.adicionar_nodo(i1)
        self.analizador.adicionar_nodo(tl)
        self.analizador.adicionar_nodo(s2)
        self.analizador.adicionar_nodo(p)

        self.mostrar_pila_resultante()

    def proceso7(self):
        # 7. [T-L] i1,s1 --> * [P] s2 {mul} i2,i3,s3 [T-L] i4,s4

        self.mostrar_paso(
            "#7: [T-L] i1,s1 --> * [P] s2 {mul} i2,i3,s3 [T-L] i4,s4",
            "Con entrada * y tope [T-L], la tabla indica que continúa una multiplicación.",
            "REEMPLACE [T-L], i1 y s1 por s4, i4, [T-L], s3, i3, i2, {mul}, s2, [P]. AVANCE.",
        )

        u = self.analizador.ultimo()

        nt_i1 = self.analizador.getnode(u - 1)
        nt_s1 = self.analizador.getnode(u - 2)

        s4 = NoTerminal("s4", nt_s1.get_direc(), 0)
        i4 = NoTerminal("i4", 0, 0)
        tl = NoTerminal("tl", 0, 0)

        s3 = NoTerminal("s3", u - 1, 0)

        i3 = NoTerminal("i3", 0, 0)
        i2 = NoTerminal("i2", 0, 0)
        i2.copiar_desde(nt_i1)

        mul_nodo = NoTerminal("mul", 0, 0)

        s2 = NoTerminal("s2", u + 2, 0)
        p = NoTerminal("p", 0, 0)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)

        self.analizador.adicionar_nodo(s4)
        self.analizador.adicionar_nodo(i4)
        self.analizador.adicionar_nodo(tl)
        self.analizador.adicionar_nodo(s3)
        self.analizador.adicionar_nodo(i3)
        self.analizador.adicionar_nodo(i2)
        self.analizador.adicionar_nodo(mul_nodo)
        self.analizador.adicionar_nodo(s2)
        self.analizador.adicionar_nodo(p)

        self.avance()
        self.mostrar_pila_resultante()

    def proceso8(self):
        # 8. [T-L] i1,s1 --> / [P] s2 {div} i2,i3,s3 [T-L] i4,s4

        self.mostrar_paso(
            "#8: [T-L] i1,s1 --> / [P] s2 {div} i2,i3,s3 [T-L] i4,s4",
            "Con entrada / y tope [T-L], la tabla indica que continúa una división.",
            "REEMPLACE [T-L], i1 y s1 por s4, i4, [T-L], s3, i3, i2, {div}, s2, [P]. AVANCE.",
        )

        u = self.analizador.ultimo()

        nt_i1 = self.analizador.getnode(u - 1)
        nt_s1 = self.analizador.getnode(u - 2)

        s4 = NoTerminal("s4", nt_s1.get_direc(), 0)
        i4 = NoTerminal("i4", 0, 0)
        tl = NoTerminal("tl", 0, 0)

        s3 = NoTerminal("s3", u - 1, 0)

        i3 = NoTerminal("i3", 0, 0)
        i2 = NoTerminal("i2", 0, 0)
        i2.copiar_desde(nt_i1)

        div_nodo = NoTerminal("div", 0, 0)

        s2 = NoTerminal("s2", u + 2, 0)
        p = NoTerminal("p", 0, 0)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)

        self.analizador.adicionar_nodo(s4)
        self.analizador.adicionar_nodo(i4)
        self.analizador.adicionar_nodo(tl)
        self.analizador.adicionar_nodo(s3)
        self.analizador.adicionar_nodo(i3)
        self.analizador.adicionar_nodo(i2)
        self.analizador.adicionar_nodo(div_nodo)
        self.analizador.adicionar_nodo(s2)
        self.analizador.adicionar_nodo(p)

        self.avance()
        self.mostrar_pila_resultante()

    def proceso9(self):
        # 9. [T-L] i1,s1 --> e
        # s1 <-- i1

        self.mostrar_paso(
            "#9: [T-L] i1,s1 --> e",
            "Con entrada +, -, ), o ¬ y tope [T-L], no hay más multiplicaciones ni divisiones.",
            "Copia s1 <-- i1. Luego hace POP de [T-L], i1 y s1. RETIENE.",
        )

        u = self.analizador.ultimo()

        nt_i1 = self.analizador.getnode(u - 1)
        nt_s1 = self.analizador.getnode(u - 2)

        destino = self.analizador.getnode(nt_s1.get_direc())
        destino.copiar_desde(nt_i1)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)

        self.mostrar_pila_resultante()

    def proceso10(self):
        # 10. [P] s1 --> [F] s2 [P-L] i1,s3

        self.mostrar_paso(
            "#10: [P] s1 --> [F] s2 [P-L] i1,s3",
            "Con entrada i o ( y tope [P], la tabla de control indica aplicar #10.",
            "REEMPLACE [P] y su atributo s1 por s3, i1, [P-L], s2, [F]. RETIENE.",
        )

        u = self.analizador.ultimo()
        nt_s1 = self.analizador.getnode(u - 1)

        s3 = NoTerminal("s3", nt_s1.get_direc(), 0)
        i1 = NoTerminal("i1", 0, 0)
        pl = NoTerminal("pl", 0, 0)
        s2 = NoTerminal("s2", u, 0)
        f = NoTerminal("f", 0, 0)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)

        self.analizador.adicionar_nodo(s3)
        self.analizador.adicionar_nodo(i1)
        self.analizador.adicionar_nodo(pl)
        self.analizador.adicionar_nodo(s2)
        self.analizador.adicionar_nodo(f)

        self.mostrar_pila_resultante()

    def proceso11(self):
        # 11. [P-L] i1,s1 --> ^ [P] s2 {exp} i2,i3,s3

        self.mostrar_paso(
            "#11: [P-L] i1,s1 --> ^ [P] s2 {exp} i2,i3,s3",
            "Con entrada ^ y tope [P-L], la tabla indica que se reconoce una potencia.",
            "REEMPLACE [P-L], i1 y s1 por s3, i3, i2, {exp}, s2, [P]. AVANCE.",
        )

        u = self.analizador.ultimo()

        nt_i1 = self.analizador.getnode(u - 1)
        nt_s1 = self.analizador.getnode(u - 2)

        s3 = NoTerminal("s3", nt_s1.get_direc(), 0)

        i3 = NoTerminal("i3", 0, 0)
        i2 = NoTerminal("i2", 0, 0)
        i2.copiar_desde(nt_i1)

        exp_nodo = NoTerminal("exp", 0, 0)

        s2 = NoTerminal("s2", u - 1, 0)
        p = NoTerminal("p", 0, 0)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)

        self.analizador.adicionar_nodo(s3)
        self.analizador.adicionar_nodo(i3)
        self.analizador.adicionar_nodo(i2)
        self.analizador.adicionar_nodo(exp_nodo)
        self.analizador.adicionar_nodo(s2)
        self.analizador.adicionar_nodo(p)

        self.avance()
        self.mostrar_pila_resultante()

    def proceso12(self):
        # 12. [P-L] i1,s1 --> e
        # s1 <-- i1

        self.mostrar_paso(
            "#12: [P-L] i1,s1 --> e",
            "Con entrada +, -, *, /, ), o ¬ y tope [P-L], no hay operador de potencia.",
            "Copia s1 <-- i1. Luego hace POP de [P-L], i1 y s1. RETIENE.",
        )

        u = self.analizador.ultimo()

        nt_i1 = self.analizador.getnode(u - 1)
        nt_s1 = self.analizador.getnode(u - 2)

        destino = self.analizador.getnode(nt_s1.get_direc())
        destino.copiar_desde(nt_i1)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)

        self.mostrar_pila_resultante()

    def proceso13(self):
        # 13. [F] s1 --> ( [E] s2 )

        self.mostrar_paso(
            "#13: [F] s1 --> ( [E] s2 )",
            "Con entrada ( y tope [F], se reconoce una expresión entre paréntesis.",
            "REEMPLACE [F] y su atributo s1 por ), s2, [E]. AVANCE.",
        )

        u = self.analizador.ultimo()
        nt_s1 = self.analizador.getnode(u - 1)

        par_derecho = NoTerminal(")", 0, 0)
        s2 = NoTerminal("s2", nt_s1.get_direc(), 0)
        e = NoTerminal("e", 0, 0)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)

        self.analizador.adicionar_nodo(par_derecho)
        self.analizador.adicionar_nodo(s2)
        self.analizador.adicionar_nodo(e)

        self.avance()
        self.mostrar_pila_resultante()

    def proceso14(self):
        # 14. [F] s1 --> I

        self.mostrar_paso(
            "#14: [F] s1 --> I",
            "Con entrada i y tope [F], se reconoce un número.",
            "Guarda el valor del token i en la dirección indicada por s1. POP de [F] y s1. AVANCE.",
        )

        u = self.analizador.ultimo()

        elemento = self.lex1.dar_elemento(self.indice)
        nt_s1 = self.analizador.getnode(u - 1)

        destino = self.analizador.getnode(nt_s1.get_direc())

        lexema = elemento.dar_lexema()

        destino.set_atributos(elemento.dar_valor(), lexema, lexema, lexema)

        print("Valor del I =", elemento.dar_valor())

        self.avance()

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)

        self.mostrar_pila_resultante()

    def proceso_parentesis_cierre(self):
        # Terminal ) contra entrada ).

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
    # SÍMBOLOS DE ACCIÓN
    # =========================================================

    def suma(self):
        self.mostrar_paso(
            "{suma}: s3 <-- suma(i2,i3)",
            "El tope de pila es {suma}; ya están disponibles i2 e i3.",
            "Calcula valor, infija, postfija y prefija. Guarda el resultado en la dirección de s3. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i2 = self.analizador.getnode(u - 1)
        i3 = self.analizador.getnode(u - 2)
        s3 = self.analizador.getnode(u - 3)

        resultado = NoTerminal("resultado", 0, 0)
        resultado.set_atributos(
            i2.valor + i3.valor,
            "(" + i2.infija + "+" + i3.infija + ")",
            i2.postfija + " " + i3.postfija + " +",
            "+ " + i2.prefija + " " + i3.prefija,
        )

        destino = self.analizador.getnode(s3.get_direc())
        destino.copiar_desde(resultado)

        print("Elementos a sumar", i2.valor, i3.valor)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def resta(self):
        self.mostrar_paso(
            "{resta}: s3 <-- resta(i2,i3)",
            "El tope de pila es {resta}; ya están disponibles i2 e i3.",
            "Calcula valor, infija, postfija y prefija. Guarda el resultado en la dirección de s3. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i2 = self.analizador.getnode(u - 1)
        i3 = self.analizador.getnode(u - 2)
        s3 = self.analizador.getnode(u - 3)

        resultado = NoTerminal("resultado", 0, 0)
        resultado.set_atributos(
            i2.valor - i3.valor,
            "(" + i2.infija + "-" + i3.infija + ")",
            i2.postfija + " " + i3.postfija + " -",
            "- " + i2.prefija + " " + i3.prefija,
        )

        destino = self.analizador.getnode(s3.get_direc())
        destino.copiar_desde(resultado)

        print("Elementos a restar", i2.valor, i3.valor)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def mul(self):
        self.mostrar_paso(
            "{mul}: s3 <-- mul(i2,i3)",
            "El tope de pila es {mul}; ya están disponibles i2 e i3.",
            "Calcula valor, infija, postfija y prefija. Guarda el resultado en la dirección de s3. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i2 = self.analizador.getnode(u - 1)
        i3 = self.analizador.getnode(u - 2)
        s3 = self.analizador.getnode(u - 3)

        resultado = NoTerminal("resultado", 0, 0)
        resultado.set_atributos(
            i2.valor * i3.valor,
            "(" + i2.infija + "*" + i3.infija + ")",
            i2.postfija + " " + i3.postfija + " *",
            "* " + i2.prefija + " " + i3.prefija,
        )

        destino = self.analizador.getnode(s3.get_direc())
        destino.copiar_desde(resultado)

        print("Elementos a multiplicar", i2.valor, i3.valor)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def div(self):
        self.mostrar_paso(
            "{div}: s3 <-- div(i2,i3)",
            "El tope de pila es {div}; ya están disponibles i2 e i3.",
            "Calcula valor, infija, postfija y prefija. Guarda el resultado en la dirección de s3. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i2 = self.analizador.getnode(u - 1)
        i3 = self.analizador.getnode(u - 2)
        s3 = self.analizador.getnode(u - 3)

        if i3.valor == 0:
            self.rechace("Error en {div}: división entre cero")

        resultado = NoTerminal("resultado", 0, 0)
        resultado.set_atributos(
            i2.valor / i3.valor,
            "(" + i2.infija + "/" + i3.infija + ")",
            i2.postfija + " " + i3.postfija + " /",
            "/ " + i2.prefija + " " + i3.prefija,
        )

        destino = self.analizador.getnode(s3.get_direc())
        destino.copiar_desde(resultado)

        print("Elementos a dividir", i2.valor, i3.valor)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def exp(self):
        self.mostrar_paso(
            "{exp}: s3 <-- exp(i2,i3)",
            "El tope de pila es {exp}; ya están disponibles i2 e i3.",
            "Calcula la potencia, infija, postfija y prefija. Guarda el resultado en la dirección de s3. POP, RETIENE.",
        )

        u = self.analizador.ultimo()

        i2 = self.analizador.getnode(u - 1)
        i3 = self.analizador.getnode(u - 2)
        s3 = self.analizador.getnode(u - 3)

        resultado = NoTerminal("resultado", 0, 0)
        resultado.set_atributos(
            i2.valor**i3.valor,
            "(" + i2.infija + "^" + i3.infija + ")",
            i2.postfija + " " + i3.postfija + " ^",
            "^ " + i2.prefija + " " + i3.prefija,
        )

        destino = self.analizador.getnode(s3.get_direc())
        destino.copiar_desde(resultado)

        print("Elementos a potenciar", i2.valor, i3.valor)

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)
        self.analizador.remove_nodo(u - 2)
        self.analizador.remove_nodo(u - 3)

        self.mostrar_pila_resultante()

    def respuesta(self):
        self.mostrar_paso(
            "{respuesta}: mostrar resultado final",
            "El tope de pila es {respuesta}; ya se calculó la expresión completa.",
            "Muestra valor, infija, postfija y prefija. Luego hace POP de {respuesta} e i1. RETIENE.",
        )

        u = self.analizador.ultimo()

        i1 = self.analizador.getnode(u - 1)

        print("\nResultado =", i1.valor)
        print("Infija =", i1.infija)
        print("Postfija =", i1.postfija)
        print("Prefija =", i1.prefija)

        self.resultado_final = i1

        self.analizador.remove_nodo(u)
        self.analizador.remove_nodo(u - 1)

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
        # Autómata simple para enteros y decimales positivos.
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
