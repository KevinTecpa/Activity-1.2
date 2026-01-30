import pandas as pd
import numpy as np

# Exporta el archivo
df = pd.read_csv("ExportedData.csv")

# Toma el sample aleatoria de tamaño n=10
n = 10
sample = df['Accel (Resultant) (m/s²) Run 1'].sample(n=n, random_state=42)

# Imprime los datos generados
print("Random sample (n=10) of resultant acceleration:")
print(sample.to_numpy())
