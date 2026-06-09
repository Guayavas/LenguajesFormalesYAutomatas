class Lexico:
    def __init__(self):
        # Lista donde se guardan los tokens de la cadena.
        self.cadena = []

    def adicionar_elemento(self, elemento):
        # Agrega un token al análisis léxico.
        self.cadena.append(elemento)

    def dar_elemento(self, indice):
        # Retorna el token ubicado en una posición específica.
        return self.cadena[indice]

    def dar_tamaño_cadena(self):
        # Retorna cuántos tokens tiene la cadena léxica.
        return len(self.cadena)

    def cadena_lexico(self):
        # Construye la cadena léxica usando solo los tipos.
        # Ejemplo: 25+3 --> i+i¬
        cadena = ""

        for elemento in self.cadena:
            cadena += elemento.dar_tipo()

        return cadena

    def mostrar_lexico(self):
        # Muestra los tokens reconocidos por el analizador léxico.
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
