from sklearn.linear_model import LinearRegression
import numpy as np

# Datos de entrenamiento
X = np.array([[1],[2],[3],[4]])
y = np.array([2,4,6,8])

# Crear modelo
modelo = LinearRegression()

# Entrenar modelo
modelo.fit(X, y)

# Realizar predicción
resultado = modelo.predict([[5]])

print("La predicción es:", resultado)