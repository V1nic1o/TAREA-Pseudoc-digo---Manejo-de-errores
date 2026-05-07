# Analizador léxico (entrega)

**Alumno:** _(Vinicio Valdez)_  
`scanner_simple.py`: escaneo **carácter a carácter**, **línea/columna**, errores reportados y **sigue** hasta el final.

**Ejecutar:** `python3 scanner_simple.py` (Python 3).

---

## 1. Pseudocódigo (resumen)

Inicializar línea=1, columna=1. Por cada carácter: saltos de línea/espacios actualizan posición; letras → identificador; dígitos → número (error si hay **segundo** `.` en el literal); `"` → cadena (error si no cierra); símbolos sueltos; resto → error. Siempre **avanzar** y continuar.

---

## 2. Errores léxicos del fragmento

| Línea | Fragmento | Error | Acción |
|------:|------------|-------|--------|
| 3 | `"Carlos;` sin `"` de cierre | Cadena no terminada | Marcar posición de la `"`; seguir (p. ej. hasta `;`). |
| 4 | `#` | Símbolo no válido | Reportar; omitir `#` y continuar. |
| 5 | `8.5.2` | Número mal formado (doble `.`) | Reportar en el 2.º `.`; seguir hasta `;`. |

*(Líneas 1–2: sin error léxico en este modelo.)*

---

## 3. AFD (esquema corto)

**Identificadores:** `q0` —`L`→ `q1` (acepta); `q1` —`L,D`→ `q1`; con separador se acepta el lexema. Desde `q0`, si entra `D` → no es este AFD; símbolo ilegal → error.

**Enteros:** `q0` —`D`→ `q1` (acepta); `q1` —`D`→ `q1`; `q1` —`L`→ **error** (número mal formado, según el ejercicio); separador → fin del token.

---

## 4. Lexer “real”

AFD o tablas desde **regex**; salida en **tokens**, no solo validar caracteres.

---

## 5. Diagramas (AFD)

`L` = letra (y `_` si aplica), `D` = dígito, `O` = separador / fin de lexema. En GitHub estos bloques se renderizan solos.

### Identificadores

```mermaid
stateDiagram-v2
    direction LR
    [*] --> q0
    q0 --> q1 : L
    q0 --> qNum : D (no es ID)
    q0 --> qErr : símbolo ilegal
    q1 --> q1 : L o D
    q1 --> [*] : O (acepta lexema)
```

### Números enteros (letra después de dígitos = mal formado)

```mermaid
stateDiagram-v2
    direction LR
    [*] --> q0
    q0 --> q1 : D
    q0 --> [*] : no D
    q1 --> q1 : D
    q1 --> qM : L (error)
    q1 --> [*] : separador (acepta ENTERO)
    qM --> [*]
```
