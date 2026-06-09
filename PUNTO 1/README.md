PUNTO 1 - Analizador sintáctico recursivo lógico-aritmético

Ejecución:
    python main.py

Archivos:
    elemento.py          -> representa cada token del léxico.
    lexico.py            -> guarda la lista de tokens.
    no_terminal.py       -> representa atributos heredados/sintetizados.
    parser_recursivo.py  -> parser descendente recursivo con la gramática de 33 producciones.
    main.py              -> pruebas del analizador.

Operadores soportados:
    Lógicos:       |, &
    Relacionales:  <, >, <=, >=, ==, !=
    Aritméticos:   +, -, *, /, ^
    Paréntesis:    (, )
    Fin de cadena: ¬

Notas:
    - Si la cadena no tiene ¬, el programa lo agrega automáticamente.
    - Los números pueden ser enteros o decimales.
    - Se acepta punto decimal y coma decimal.
    - Se rechaza 5&6 o 5|8 porque & y | requieren operandos relacionales.
    - Se rechaza 6>10>50 porque la gramática no permite relacionales consecutivos.
