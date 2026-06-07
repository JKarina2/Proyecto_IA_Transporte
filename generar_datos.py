import pandas as pd
import numpy as np

np.random.seed(42)
n_muestras = 500

hora_pico = np.random.choice([0, 1], size=n_muestras, p=[0.4, 0.6])
dia_semana = np.random.choice([0, 1], size=n_muestras, p=[0.2, 0.8])
clima = np.random.choice([0, 1], size=n_muestras, p=[0.7, 0.3])
incidente = np.random.choice([0, 1], size=n_muestras, p=[0.85, 0.15])

def calcular_congestion(hp, ds, cl, inc):
    score = hp * 2 + ds * 1 + cl * 1 + inc * 2
    if score >= 4: return 2  # Alto
    elif score >= 2: return 1 # Medio
    else: return 0           # Bajo

nivel_congestion = [calcular_congestion(hp, ds, cl, inc) for hp, ds, cl, inc in zip(hora_pico, dia_semana, clima, incidente)]

df = pd.DataFrame({
    'Hora_Pico': hora_pico,
    'Dia_Semana': dia_semana,
    'Clima': clima,
    'Incidente_Vial': incidente,
    'Nivel_Congestion': nivel_congestion
})

df.to_csv('datos_transporte.csv', index=False)
print("¡Archivo 'datos_transporte.csv' creado con éxito!")