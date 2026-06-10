from parser_recursivo import ParserRecursivo


def probar(cadena):
    print("\n====================================")
    print("Entrada:", cadena)

    try:
        parser = ParserRecursivo(cadena)
        parser.analizar()

    except SyntaxError as error:
        print("Se rechaza la secuencia")
        print(error)


if __name__ == "__main__":
    pruebas = [
        "23."
    ]

    for prueba in pruebas:
        probar(prueba)

    # Para probar una expresión manual, puedes descomentar estas líneas:
    # cadena = input("\nDigite una expresión: ")
    # probar(cadena)
