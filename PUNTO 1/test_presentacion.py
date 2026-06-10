from parser_recursivo import ParserRecursivo


def probar(cadena):
    print("\n" + "=" * 40)
    print(f"PROBANDO: {cadena}")
    print("-" * 40)

    try:
        parser = ParserRecursivo(cadena)
        parser.analizar()

    except SyntaxError as error:
        print("ESTADO: RECHAZADA")
        print(f"MOTIVO: {error}")
    except Exception as e:
        print(f"ERROR INESPERADO: {e}")


if __name__ == "__main__":
    pruebas = [
        "105.5",                        # Solo número
        "(25.5 + 30.2) + 50",           # Aritmética simple
        "((5.5 / 3) + 10) > 20 & 20.5 < 10", # Lógico-Relacional-Aritmética
        "5 > 3 & 3 < 8",                # Relacional válido
        "5 > 3 & 3",                    # Error semántico (3 no es booleano)
        "5 > 10 > 2",                   # Error sintáctico (comparación consecutiva)
        "10 / 0",                       # División por cero
        "2 ^ 3 ^ 2",                    # Exponenciación (Asociativa Izquierda)
        "3.5.2 + 1"                     # Error léxico
    ]

    for prueba in pruebas:
        probar(prueba)
