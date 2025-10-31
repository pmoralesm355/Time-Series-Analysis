import numpy as np
import matplotlib.pyplot as plt
from statsmodels.graphics.tsaplots import plot_acf
import statsmodels.api as sm

# (a) Simulación AR(1) y gráficas

# Parámetros del proceso AR(1)
phi = 0.7      # coeficiente autoregresivo
sigma = 1.0    # desviación estándar del ruido
T = 200        # número de observaciones

np.random.seed(42)  # reproducibilidad

# Simulación del proceso AR(1): X_t = phi * X_{t-1} + e_t
X = np.zeros(T)
for t in range(1, T):
    X[t] = phi * X[t-1] + np.random.normal(0, sigma)

# Gráfica de la serie
plt.figure(figsize=(8, 4))
plt.plot(X)
plt.axhline(0, color='black', linewidth=0.8)
plt.title("Serie de tiempo simulada (AR(1) con φ = 0.7)")
plt.xlabel("Tiempo t")
plt.ylabel("X_t")
plt.tight_layout()
plt.savefig("AR1_series.png")

# Gráfica de la ACF
fig = plt.figure(figsize=(8, 4))
plot_acf(X, lags=20)
plt.title("Función de autocorrelación de X_t")
plt.tight_layout()
plt.savefig("AR1_ACF.png")

plt.show()

# (b) Estimación de φ por regresión lineal: X_t = β X_{t-1} + ε_t


# Variable dependiente: X_t (desde t=1 hasta T-1)
y = X[1:]
# Regressor: X_{t-1} (desde t=0 hasta T-2)
X_lag = X[:-1]

# statsmodels espera matriz 2D para los regresores
X_lag_2d = X_lag.reshape(-1, 1)

# Modelo OLS sin constante (porque el AR(1) simulado no tiene término constante)
model = sm.OLS(y, X_lag_2d)
result = model.fit()

phi_est = result.params[0]
print(f"Estimación de φ (OLS): {phi_est:.4f}")

with open("AR1_OLS_summary.txt", "w") as f:
    f.write(result.summary().as_text())