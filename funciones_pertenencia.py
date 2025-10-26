# funciones_pertenencia.py

def triangular(x, a, b, c):
    """Función de pertenencia triangular: a < b < c."""
    if x <= a or x >= c:
        return 0.0
    elif a < x < b:
        return (x - a) / (b - a)
    elif b <= x < c:
        return (c - x) / (c - b)
    else:
        return 0.0

def trapezoidal(x, a, b, c, d):
    """Función de pertenencia trapezoidal: a < b <= c < d."""
    if x <= a or x >= d:
        return 0.0
    elif a < x < b:
        return (x - a) / (b - a)
    elif b <= x <= c:
        return 1.0
    elif c < x < d:
        return (d - x) / (d - c)
    else:
        return 0.0

if __name__ == "__main__":
    # "Temperatura cálida" (trapecio) en rango 0–40 °C
    a, b, c, d = 20, 26, 32, 36
    x = 25  # temperatura a evaluar

    mu = trapezoidal(x, a, b, c, d)
    print(f"Grado de pertenencia de {x} °C a 'cálida': {mu:.2f}")
