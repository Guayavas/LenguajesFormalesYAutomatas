class Analizador:
    def __init__(self):
        self.pila = []

    def adicionar_nodo(self, nodo):
        self.pila.append(nodo)

    def remove_nodo(self, indice):
        self.pila.pop(indice)

    def getnode(self, indice):
        return self.pila[indice]

    def ultimo(self):
        return len(self.pila) - 1

    def mostrar_cadena_pila(self):
        print("\nPILA DESDE FONDO HASTA TOPE")
        print("--------------------------------")

        for i, nodo in enumerate(self.pila):
            marca = ""

            if i == self.ultimo():
                marca = "  <-- TOPE"

            print(f"{i}: {nodo}{marca}")

        print("--------------------------------\n")
