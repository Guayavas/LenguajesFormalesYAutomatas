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
