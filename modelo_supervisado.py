import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt

# 1. Leer la tabla que creamos antes
df = pd.read_csv('datos_transporte.csv')

X = df[['Hora_Pico', 'Dia_Semana', 'Clima', 'Incidente_Vial']]
y = df['Nivel_Congestion']

# 2. Separar los datos para entrenar la mente de la IA
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Crear el Árbol de Decisión (El mapa de preguntas de Sí o No)
modelo = DecisionTreeClassifier(criterion='entropy', max_depth=3, random_state=42)
modelo.fit(X_train, y_train)

# 4. Dibujar el mapa en una imagen para el profesor
plt.figure(figsize=(10,6))
plot_tree(modelo, feature_names=X.columns, class_names=['Bajo', 'Medio', 'Alto'], filled=True)
plt.savefig('arbol_decision.png')
print("¡Excelente! La imagen 'arbol_decision.png' se guardó en tu carpeta.")