class NoTerminal:
    def __init__(self, nombre="", direc=0, valor=None):
        """
        Representa una celda de la pila.

        En esta versión formal, cada atributo ocupa una celda independiente.

        Ejemplos:
        - nombre = "e"      -> no terminal <E>
        - nombre = "el"     -> no terminal <E-L>
        - nombre = "s1"     -> atributo sintetizado
        - nombre = "i1"     -> atributo heredado
        - nombre = "sumVal" -> símbolo de acción
        - nombre = "+"      -> terminal

        direc:
        - Guarda la posición de destino dentro de la pila.
        - Se usa cuando una celda sintetizada debe copiar su valor a otra celda.

        valor:
        - Guarda un solo dato.
        - Puede ser número, infija, postfija o prefija.
        """

        self.nombre = nombre
        self.direc = direc
        self.valor = valor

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

    def copiar_desde(self, otro):
        """
        Copia el valor de otra celda.

        Ejemplos:
        i1 <-- s5
        i2 <-- s6
        s1 <-- s9
        """

        self.valor = otro.get_valor()

    def __str__(self):
        return f"{self.nombre}(dir={self.direc}, valor={self.valor})"

    def __repr__(self):
        return self.__str__()
