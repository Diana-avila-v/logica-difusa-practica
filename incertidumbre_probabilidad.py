# incertidumbre_probabilidad.py
import random

def simular_dado(n=10, seed=42):
    random.seed(seed)  # Para resultados reproducibles en la entrega
    tiradas = [random.randint(1, 6) for _ in range(n)]
    exitos = sum(1 for t in tiradas if t > 4)  # 5 o 6
    prob_estimada = exitos / n
    return tiradas, exitos, prob_estimada

if __name__ == "__main__":
    tiradas, exitos, p = simular_dado()
    print("Tiradas:", tiradas)
    print("Veces que salió >4:", exitos)
    print(f"Probabilidad estimada: {p:.2f}")
