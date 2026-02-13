import numpy as np
import matplotlib.pyplot as plt

# 1. Créer des valeurs de z
z = np.linspace(-10, 10, 100)

# 2. Fonction sigmoïde
def sigmoid(z):
    return 1 / (1 + np.exp(-z))

# 3. Calculer y
y = sigmoid(z)

# 4. Tracer
plt.figure(figsize=(8,5))
plt.plot(z, y)
plt.axhline(0.5, color='red', linestyle='--')  # seuil de décision
plt.title("Courbe de la fonction Sigmoïde")
plt.xlabel("z")
plt.ylabel("Probabilité")
plt.grid()
plt.show()
