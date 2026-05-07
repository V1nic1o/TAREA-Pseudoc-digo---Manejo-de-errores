"""
Escáner léxico simple: lee carácter a carácter, detecta símbolos no válidos,
registra línea y columna, y continúa el análisis.
"""

from __future__ import annotations

import string
from dataclasses import dataclass


# Conjunto mínimo de caracteres "válidos" para un lenguaje estilo C (ajustable).
LETTERS = set(string.ascii_letters + "_")
DIGITS = set(string.digits)
WHITESPACE = set(" \t\r")
NEWLINE = "\n"

# Operadores y delimitadores habituales en el ejemplo de la actividad.
SINGLE_SYMBOLS = set(";=+-*/(){}[],.<>!&|^~%?:#")  # incluye # para detectarlo explícitamente


@dataclass
class LexicalIssue:
    line: int
    column: int
    char: str
    message: str


def scan_with_invalid_symbol_report(
    source: str,
    *,
    treat_hash_as_invalid: bool = True,
) -> list[LexicalIssue]:
    """
    Recorre `source` y reporta caracteres que no pueden iniciar ni formar
    parte de un token reconocido en este modelo simplificado.

    Nota: no implementa strings ni números completos; sirve como base para
    extender a AFD/regex y generación de tokens.
    """
    issues: list[LexicalIssue] = []
    line = 1
    col = 1

    i = 0
    n = len(source)

    def advance() -> None:
        nonlocal i, line, col
        if i < n and source[i] == NEWLINE:
            line += 1
            col = 1
        else:
            col += 1
        i += 1

    while i < n:
        c = source[i]

        if c in NEWLINE:
            advance()
            continue
        if c in WHITESPACE:
            advance()
            continue
        if c in LETTERS:
            # identificador o palabra reservada (solo consumimos caracteres válidos)
            advance()
            while i < n and (source[i] in LETTERS or source[i] in DIGITS):
                advance()
            continue
        if c in DIGITS:
            advance()
            while i < n and source[i] in DIGITS:
                advance()
            if i < n and source[i] == ".":
                advance()
                while i < n and source[i] in DIGITS:
                    advance()
                if i < n and source[i] == ".":
                    issues.append(
                        LexicalIssue(line, col, source[i], "literal numérico mal formado (punto extra)")
                    )
            continue
        if c == '"':
            quote_line, quote_col = line, col
            advance()
            while i < n and source[i] != '"' and source[i] != NEWLINE:
                advance()
            if i < n and source[i] == '"':
                advance()
            else:
                issues.append(
                    LexicalIssue(quote_line, quote_col, '"', "cadena sin cerrar (falta comilla de cierre)")
                )
            continue
        if c in SINGLE_SYMBOLS:
            if treat_hash_as_invalid and c == "#":
                issues.append(LexicalIssue(line, col, c, "símbolo no permitido en identificadores/tokens"))
            advance()
            continue

        issues.append(LexicalIssue(line, col, c, "símbolo no reconocido"))
        advance()

    return issues


def main() -> None:
    fragment = """int edad = 20;
float salario = 1500.00;
string nombre = "Carlos;
int #contador = 0;
float nota = 8.5.2;
"""
    for issue in scan_with_invalid_symbol_report(fragment):
        print(f"Línea {issue.line}, col {issue.column}: {issue.message!r} (char={issue.char!r})")


if __name__ == "__main__":
    main()
