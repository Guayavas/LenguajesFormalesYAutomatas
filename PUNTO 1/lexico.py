class Lexico:
    def __init__(self):
        self.cadena = [] #34.5+3.4 en lexico sería:i+i
        #34.5+2
        #i+i^i
        #i= Elemento de tipo "i" representa un número, y su valor es el número que representa.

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

