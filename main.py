import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# datos
edades = np.array([
    21, 20, 20, 19, 28, 21, 18, 21, 25, 19,
    20, 20, 21, 19, 19, 21, 19, 25, 25, 19,
    19, 20, 21, 20, 19, 24, 22, 19, 34, 20,
    26, 27, 20, 20, 25, 25, 19, 19, 24, 19,
    23, 19, 19, 19, 30, 20, 22
])

print(edades)
s = pd.Series(edades)

# medidas estadisticas
media = np.mean(edades)
mediana = np.median(edades)
moda = s.mode()[0]
varianza = np.var(edades)
desv = np.std(edades)
rango = np.max(edades) - np.min(edades)

print("Media:", media)
print("Mediana:", mediana)
print("Moda:", moda)
print("Varianza:", varianza)
print("Desviación estándar:", desv)
print("Rango:", rango)

#percentile
q1 = np.percentile(edades, 25)
q2 = np.percentile(edades, 50)
q3 = np.percentile(edades, 75)

print("Q1:", q1)
print("Q2:", q2)
print("Q3:", q3)

# grafico
plt.figure(figsize=(8,5))

sns.histplot(edades, bins=8, kde=True)

plt.title("Distribución de Edades")
plt.xlabel("Edades")
plt.ylabel("Frecuencia")

plt.grid(True)
plt.show()