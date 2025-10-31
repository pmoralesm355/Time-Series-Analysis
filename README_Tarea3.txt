Tarea 3 – Análisis de Datos
Repositorio: Time-Series-Analysis

Descripción
Este repositorio contiene los códigos solicitados en la Tarea 3 para:

Simular una serie de ruido blanco y graficar su función de autocorrelación (ACF).

Simular y analizar un proceso AR(1) estacionario, graficar la serie y la ACF, y estimar el parámetro por mínimos cuadrados ordinarios (OLS).

Los resultados gráficos y el resumen de la estimación se generan en la misma carpeta de trabajo.

Contenido del repositorio

Ejercicio3b.py
Simula ruido blanco N(0,1), calcula la ACF muestral hasta un rezago dado y genera el gráfico.
Salida: white_noise_acf.png

Ejercicio6.py
Simula un proceso AR(1) con phi = 0.7, sigma = 1 y T = 200, grafica la serie y su ACF, y estima phi con OLS usando statsmodels.
Salidas:

AR1_series.png (serie simulada)

AR1_ACF.png (ACF de la serie)

AR1_OLS_summary.txt (resumen de la regresión X_t = beta X_{t-1} + epsilon_t, donde phi^ = beta^)

README_Tarea3.txt
Nota original incluida en la carpeta.

Requerimientos

Python 3.9 o superior

Paquetes:

numpy

matplotlib

statsmodels

Instalación rápida:
pip install numpy matplotlib statsmodels

Ejecución

Ejercicio 3(b) – Ruido blanco y ACF
python Ejercicio3b.py
Salida generada:
white_noise_acf.png

Ejercicio 6 – Proceso AR(1)
python Ejercicio6.py
Salidas generadas:
AR1_series.png
AR1_ACF.png
AR1_OLS_summary.txt
Además, en consola se imprime la estimación de phi, por ejemplo:
Estimación de φ (OLS): 0.6527