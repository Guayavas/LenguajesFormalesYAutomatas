class Elemento:
    def __init__(self, tipo, valor=0, indice=0, lexema=""):
        # tipo representa el símbolo reconocido por el léxico.
        # Ejemplo: i, +, -, *, /, ^, (, ), ¬
        self.tipo = tipo

        # valor guarda el valor numérico cuando el token es i.
        # Para operadores y paréntesis se deja en 0.
        self.valor = valor

        # índice indica la posición del token dentro de la cadena léxica.
        self.indice = indice

        # lexema guarda cómo venía escrito el número originalmente.
        # Ejemplo: si la entrada es 5.4, tipo = i, valor = 5.4, lexema = "5.4"
        self.lexema = lexema

    def dar_tipo(self):
        return self.tipo

    def dar_valor(self):
        return self.valor

    def dar_indice(self):
        return self.indice

    def dar_lexema(self):
        return self.lexema
