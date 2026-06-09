class Elemento:
    def __init__(self, tipo, valor=0, indice=0, lexema=""):
        """
        Representa un token generado por el analizador léxico.

        Ejemplos:
        - tipo = "i", valor = 5, lexema = "5"
        - tipo = "+", valor = 0, lexema = "+"
        - tipo = "(", valor = 0, lexema = "("
        - tipo = "¬", valor = 0, lexema = "¬"
        """

        # Símbolo reconocido por el léxico.
        # Puede ser: i, +, -, *, /, ^, (, ), ¬
        self.tipo = tipo

        # Valor numérico del token.
        # Solo se usa realmente cuando tipo == "i".
        self.valor = valor

        # Posición del token dentro de la lista léxica.
        self.indice = indice

        # Texto original del token.
        # Para números conserva cómo fue escrito.
        # Ejemplo: "5", "3.14", "8.0"
        self.lexema = lexema

        # Si no se envía lexema, se usa el tipo como representación textual.
        if self.lexema == "":
            self.lexema = self.tipo

    def dar_tipo(self):
        return self.tipo

    def dar_valor(self):
        return self.valor

    def dar_indice(self):
        return self.indice

    def dar_lexema(self):
        return self.lexema

    def __str__(self):
        return f"Elemento(tipo={self.tipo}, valor={self.valor}, lexema={self.lexema})"

    def __repr__(self):
        return self.__str__()
