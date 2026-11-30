# Sac a dos - PSO binaire

import random, math

poids   = [12, 2, 1, 1, 4, 7, 3, 5]
valeurs = [ 4, 2, 1, 2, 10, 8, 5, 6]
CAPACITE = 15
n = len(poids)

def fitness(x):
    P = sum(poids[i] * x[i] for i in range(n))
    V = sum(valeurs[i] * x[i] for i in range(n))
    if P > CAPACITE:
        return 0
    return V

def sigmoide(v):
    return 1 / (1 + math.exp(-v))

NB_PART = 20
NB_ITER = 100
w, c1, c2 = 0.7, 1.5, 1.5

X = [[random.randint(0, 1) for j in range(n)] for i in range(NB_PART)]
V = [[0.0] * n for i in range(NB_PART)]
pbest = [x[:] for x in X]
gbest = max(X, key=fitness)[:]

for it in range(NB_ITER):
    for i in range(NB_PART):
        for j in range(n):
            r1, r2 = random.random(), random.random()
            V[i][j] = w * V[i][j] + c1 * r1 * (pbest[i][j] - X[i][j]) + c2 * r2 * (gbest[j] - X[i][j])
            # nouvelle position : 1 avec probabilite sigmoide(v)
            if random.random() < sigmoide(V[i][j]):
                X[i][j] = 1
            else:
                X[i][j] = 0
        if fitness(X[i]) > fitness(pbest[i]):
            pbest[i] = X[i][:]
            if fitness(X[i]) > fitness(gbest):
                gbest = X[i][:]

print("Objets pris :", gbest)
print("Valeur :", fitness(gbest), "| Poids :", sum(poids[i] * gbest[i] for i in range(n)))
