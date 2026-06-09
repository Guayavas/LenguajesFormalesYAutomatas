class NoTerminal:
    def __init__(self, nombre="", direc=0, valor=0):
        self.nombre = nombre
        self.direc = direc

        # Valor numérico o lógico.
        self.valor = valor

        # True o False cuando el resultado sea lógico.
        self.valor_logico = False

        # Controla si el resultado viene de una expresión relacional/lógica.
        # Esto sirve para rechazar cosas como 5&6 o 5|8.
        self.relacional = False

    def set_valor_numero(self, valor):
        self.valor = valor
        self.valor_logico = bool(valor)
        self.relacional = False

    def set_valor_logico(self, valor_logico):
        self.valor = valor_logico
        self.valor_logico = valor_logico
        self.relacional = True

    def copiar_desde(self, otro):
        self.valor = otro.valor
        self.valor_logico = otro.valor_logico
        self.relacional = otro.relacional
