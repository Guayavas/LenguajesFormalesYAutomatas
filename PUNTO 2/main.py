from parser_pila import ParserPila


def probar(cadena):
    print("\n====================================")
    print("Entrada:", cadena)

    try:
        parser = ParserPila(cadena)
        parser.analizar()

    except SyntaxError as error:
        print("Se rechaza la secuencia")
        print(error)


if __name__ == "__main__":
    pruebas = [
        "2^3^3"
    ]

    for prueba in pruebas:
        probar(prueba)

    # Para probar manualmente:
    # cadena = input("\nDigite una expresión: ")
    # probar(cadena)
