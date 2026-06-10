# Resumen de la Práctica Final - Lenguajes Formales y Autómatas

Este repositorio contiene la implementación de dos analizadores sintácticos avanzados, desarrollados como parte del curso de Lenguajes Formales. El objetivo principal es demostrar el procesamiento de gramáticas LL(1) mediante dos técnicas fundamentales de la ingeniería de compiladores.

## 1. Componentes del Proyecto

### Punto 1: Analizador Descendente Recursivo
Ubicado en la carpeta `/PUNTO 1`, este parser maneja expresiones **Lógico-Aritméticas**.
-   **Capacidad:** Procesa operadores lógicos (`|`, `&`), relacionales (`<`, `>`, `<=`, `>=`, `==`, `!=`) y aritméticos estándar.
-   **Técnica:** Implementa un descenso recursivo puro basado en una gramática de 33 producciones.
-   **Validación:** Incluye un sistema de control de tipos (numérico vs. lógico) para asegurar la validez semántica de la expresión.

### Punto 2: Analizador por Pila (No Recursivo)
Ubicado en la carpeta `/PUNTO 2`, este parser se enfoca en la **Traducción de Expresiones Aritméticas**.
-   **Capacidad:** Además de calcular el valor numérico, genera simultáneamente las representaciones **infija, postfija y prefija**.
-   **Técnica:** Utiliza una máquina de pila formal con **Atributos Granulares**. Cada atributo viaja en una celda independiente de la pila, comunicándose mediante un sistema de direccionamiento dinámico.
-   **Complejidad:** La expansión de la pila gestiona flujos de datos paralelos para las cuatro notaciones requeridas.

---

## 2. Organización de Archivos

Cada carpeta sigue una estructura modular para facilitar su mantenimiento:
-   `lexico.py` / `elemento.py`: Módulos para la fase de análisis léxico y tokenización.
-   `no_terminal.py`: Definición de las estructuras de datos para los símbolos de la gramática y sus atributos.
-   `parser_...`: El núcleo del análisis sintáctico (recursivo en el Punto 1 y por pila en el Punto 2).
-   `main.py`: Scripts de prueba para ejecutar y verificar el funcionamiento de cada analizador.

## 3. Documentación Detallada

Para una comprensión profunda de la implementación técnica, consulte los manuales específicos:
-   `EXPLICACION_PUNTO_1.md`: Detalles sobre recursión, jerarquía de operadores y control de tipos.
-   `EXPLICACION_PUNTO_2.md`: Guía sobre la arquitectura de atributos granulares y gestión de la pila.
-   `GRAMÁTICA PUNTO 2 FINAL.md`: Definición formal de las reglas y acciones semánticas del segundo punto.
-   `Practica_Final.md`: Enunciado original con los requerimientos académicos.

---
**Desarrollado para la asignatura de Lenguajes Formales y Autómatas.**
