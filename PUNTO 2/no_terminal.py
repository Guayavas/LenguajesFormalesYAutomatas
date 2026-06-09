class NoTerminal:
    def __init__(self, nombre="", direc=0, valor=0, infija="", postfija="", prefija=""):
        # nombre identifica qué hay en la pila.
        # Puede ser un no terminal, atributo o símbolo de acción.
        # Ejemplo: s, e, el, t, tl, p, pl, f, i1, s1, sum, resul.
        self.nombre = nombre

        # direc se usa principalmente en atributos sintetizados.
        # Indica en qué posición de la pila debe guardarse el resultado.
        self.direc = direc

        # valor guarda el resultado numérico.
        self.valor = valor

        # infija guarda la expresión en notación infija.
        # Ejemplo: (2+3)
        self.infija = infija

        # postfija guarda la expresión en notación postfija.
        # Ejemplo: 2 3 +
        self.postfija = postfija

        # prefija guarda la expresión en notación prefija.
        # Ejemplo: + 2 3
        self.prefija = prefija

    def get_nombre(self):
        return self.nombre

    def get_direc(self):
        return self.direc

    def get_valor(self):
        return self.valor

    def set_nombre(self, nombre):
        self.nombre = nombre

    def set_direc(self, direc):
        self.direc = direc

    def set_valor(self, valor):
        self.valor = valor

    def set_atributos(self, valor, infija, postfija, prefija):
        # Asigna los cuatro resultados que necesita el punto 2.
        self.valor = valor
        self.infija = infija
        self.postfija = postfija
        self.prefija = prefija

    def copiar_desde(self, otro):
        # Copia los atributos de otro nodo.
        # Se usa en reglas como s1 <-- s3 o i2 <-- i1.
        self.valor = otro.valor
        self.infija = otro.infija
        self.postfija = otro.postfija
        self.prefija = otro.prefija

    def __str__(self):
        # Permite mostrar la pila de forma entendible.
        return (
            f"{self.nombre} "
            f"dir={self.direc} "
            f"valor={self.valor} "
            f"inf={self.infija} "
            f"post={self.postfija} "
            f"pre={self.prefija}"
        )
