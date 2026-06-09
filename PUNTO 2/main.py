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
        "((25+3.2)*2)+7",
        "2^3^2",
        "(2^3)^2",
        "2^(3^2)",
        "2+3^2*4",
        "(2+3)^2^2",
        "2^(1+2)*3",
        "4*2^3^2",
        "100/2^3^1",
        "2^3+4^2*2",
        "3+2^2^3",
        "18/3^2+5*2",
        "(1+2)^(2+1)",
        "2^3^2/8+1",
        "5-2^3^2",
        "2^2^2^2",
        "(2+1)*2^3^1-4/2",
        "8/2^2",
        "(8/2)^2",
        "2^3*2^2+10/5",
        "9-3^2^1+4",
    ]

    for prueba in pruebas:
        probar(prueba)

    # Para probar manualmente:
    # cadena = input("\nDigite una expresión: ")
    # probar(cadena)
