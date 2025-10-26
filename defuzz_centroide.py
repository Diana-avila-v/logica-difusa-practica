# defuzz_centroide.py

def centroide(valores, grados):
    """Centroide discreto: sum(mu*x)/sum(mu)."""
    num = sum(mu * x for mu, x in zip(grados, valores))
    den = sum(grados)
    if den == 0:
        raise ValueError("La suma de grados es 0; no se puede defuzificar.")
    return num / den

if __name__ == "__main__":
    valores = [10, 20, 30]
    grados  = [0.2, 0.5, 0.8]
    x_star = centroide(valores, grados)
    print("Valores:", valores)
    print("Grados de pertenencia:", grados)
    print(f"Valor defuzificado (centroide): {x_star:.2f}")
