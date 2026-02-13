import numpy as np

# données
X = np.array([1,2,3,5,6,8])
y = np.array([0,0,0,1,1,1])

# paramètres initiaux w b
w = 0.0
b = 0.0
alpha = 0.1

# sigmoid
def sigmoid(z):
    return 1/(1+np.exp(-z))

# descente de gradient simplifiée
for i in range(1000):
    z = w*X + b
    p = sigmoid(z)
    dw = np.mean((p - y) * X)  # gradient w
    db = np.mean(p - y)        # gradient b
    w -= alpha * dw
    b -= alpha * db

print("w =", w, "b =", b)

# calcul final des probabilités
p_final = sigmoid(w*X + b)
print("Probabilités =", p_final)