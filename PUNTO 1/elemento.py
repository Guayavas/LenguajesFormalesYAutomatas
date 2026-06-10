class Elemento:
    def __init__(self, tipo, valor=0, indice=0):
        self.tipo = tipo
        self.valor = valor
        self.indice = indice

    def dar_tipo(self):
        return self.tipo

    def dar_valor(self):
        return self.valor

    def dar_indice(self):
        return self.indice

#34.5+2 --> [Elemento("i", 34.5, 0), Elemento("+", 0, 1), Elemento("i", 2, 2)]



#(34.5+2)*3 --> [Elemento("i", 34.5, 0), Elemento("+", 0, 1), Elemento("i", 2, 2), Elemento("*", 0, 3), Elemento("i", 3, 4)]

