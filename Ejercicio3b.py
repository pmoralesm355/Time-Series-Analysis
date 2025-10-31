# Simula ruido blanco N(0,1), calcula la ACF muestral y la grafica.

import sys
import numpy as np
import matplotlib.pyplot as plt

def sample_acf(x, max_lag):
    x = np.asarray(x)
    n = len(x)
    xm = x.mean()                      # media muestral
    den = np.sum((x - xm) ** 2)        # denominador común (varianza * (n-1) aprox)
    acf_vals = []
    for h in range(max_lag + 1):
        # producto cruzado desplazado h pasos
        num = np.sum((x[h:] - xm) * (x[:n - h] - xm))
        acf_vals.append(num / den)
    return np.array(acf_vals)

if __name__ == "__main__":

    # 1. Leer parámetros desde la línea de comandos (opcionales)
    #    T: longitud de la serie
    #    max_lag: rezagos a mostrar en la ACF
    #    seed: semilla aleatoria

    T = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    max_lag = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 123


    # 2. Simular ruido blanco N(0,1)

    rng = np.random.default_rng(seed)
    eps = rng.normal(loc=0.0, scale=1.0, size=T)


    # 3. Calcular ACF muestral

    r = sample_acf(eps, max_lag)


    # 4. Graficar la ACF
    #    - bandas de confianza ±1.96/sqrt(T)

    plt.figure(figsize=(8, 4.5))
    markerline, stemlines, baseline = plt.stem(range(max_lag + 1), r)
    plt.setp(stemlines, linewidth=1)

    band = 1.96 / np.sqrt(T)  # banda de referencia 95% para ruido blanco
    plt.hlines([band, -band], 0, max_lag, linestyles="--", linewidth=1)

    plt.xlabel("Rezago $h$")
    plt.ylabel("$r(h)$")
    plt.title(f"ACF muestral — Ruido blanco (T={T}, seed={seed})")
    plt.tight_layout()

    plt.savefig("white_noise_acf.png", dpi=160)
    print("Guardado: white_noise_acf.png")
