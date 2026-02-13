import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression

# Données
X = np.array([[1], [2], [3], [5], [6], [8]])
y = np.array([0, 0, 0, 1, 1, 1])

# Modèle
model = LogisticRegression()
model.fit(X, y)

# Valeurs pour tracer
X_test = np.linspace(0, 10, 100).reshape(-1, 1)
y_prob = model.predict_proba(X_test)[:,1]

# Graphique
plt.figure(figsize=(8,5))
plt.scatter(X, y, color='red', label="Données réelles")
plt.plot(X_test, y_prob, label="Courbe logistique")
plt.axhline(0.5, color='green', linestyle='--', label="Seuil 0.5")
plt.xlabel("Heures de sport")
plt.ylabel("Probabilité d'être sportif")
plt.legend()
plt.grid()
plt.show()
