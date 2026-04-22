import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Datos
edades = [
    21, 20, 20, 19, 28, 21, 18, 21, 25, 19,
    20, 20, 21, 19, 19, 21, 19, 25, 25, 19,
    19, 20, 21, 20, 19, 24, 22, 19, 34, 20,
    26, 27, 20, 20, 25, 25, 19, 19, 24, 19,
    23, 19, 19, 19, 30, 20, 22
]

print(edades)
s = pd.Series(edades)

# medidas estadisticas
media = s.mean()
mediana = s.median()
moda = s.mode()[0]
varianza = s.var()
desv = s.std()
rango = s.max() - s.min()

print("Media:", media)
print("Mediana:", mediana)
print("Moda:", moda)
print("Varianza:", varianza)
print("Desviación estándar:", desv)
print("Rango:", rango)

# percentiles
q1 = s.quantile(0.25)
q2 = s.quantile(0.50)
q3 = s.quantile(0.75)

print("Q1:", q1)
print("Q2:", q2)
print("Q3:", q3)

# grafico
sns.histplot(s, bins=8, kde=True)
plt.title("Distribución de Edades")
plt.xlabel("Edades")
plt.ylabel("Frecuencia")
plt.show()