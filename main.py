"""
Solución de una ecuación diferencial separable mediante:
1. Método analítico: separación de variables.
2. Método numérico: método de Euler.

Problema:
    dy/dt = y,    y(0) = 1
Intervalo: [0, 1]
Paso: h = 0.2

La solución exacta es y(t) = exp(t).
"""

import math


def solucion_exacta(t):
    """Devuelve la solución analítica y(t) = e^t."""
    return math.exp(t)


def metodo_euler(f, t0, y0, h, t_final):
    """
    Aproxima la solución de y' = f(t, y) usando Euler explícito.

    Devuelve una lista de tuplas (t, y_aproximada).
    """
    resultados = [(t0, y0)]
    t = t0
    y = y0

    numero_pasos = round((t_final - t0) / h)

    for _ in range(numero_pasos):
        y = y + h * f(t, y)
        t = round(t + h, 10)  # Evita errores de representación decimal.
        resultados.append((t, y))

    return resultados


def main():
    # Ecuación diferencial: y' = y
    def f(t, y):
        return y

    # Condiciones del problema
    t0 = 0.0
    y0 = 1.0
    h = 0.2
    t_final = 1.0

    aproximaciones = metodo_euler(f, t0, y0, h, t_final)

    print("Ecuación diferencial: dy/dt = y")
    print("Condición inicial: y(0) = 1")
    print(f"Intervalo: [{t0}, {t_final}] | Paso h = {h}\n")

    print(f"{'t':>6} {'Euler':>15} {'Exacta':>15} {'Error absoluto':>18}")
    print("-" * 58)

    for t, y_euler in aproximaciones:
        y_exacta = solucion_exacta(t)
        error = abs(y_exacta - y_euler)
        print(f"{t:6.1f} {y_euler:15.8f} {y_exacta:15.8f} {error:18.8f}")


if __name__ == "__main__":
    main()
