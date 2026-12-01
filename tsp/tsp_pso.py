import random, math

n = int(input("Nombre de villes : "))
villes = [(random.randint(0, 100), random.randint(0, 100)) for i in range(n)]

def dist(a, b):
    return math.sqrt((villes[a][0] - villes[b][0])**2 + (villes[a][1] - villes[b][1])**2)

def chemin(x):
    return sorted(range(n), key=lambda i: x[i])

def longueur(x):
    c = chemin(x)
    return sum(dist(c[i], c[(i + 1) % n]) for i in range(n))

Nb_Part = 30
Nb_Iter = 200
w, c1, c2 = 0.7, 1.5, 1.5

X = [[random.random() for j in range(n)] for i in range(Nb_Part)]
V = [[0.0] * n for i in range(Nb_Part)]
pbest = [x[:] for x in X]
gbest = min(X, key=longueur)[:]
for it in range(Nb_Iter):
    for i in range(Nb_Part):
        for j in range(n):
            r1, r2 = random.random(), random.random()
            V[i][j] = w * V[i][j] + c1 * r1 * (pbest[i][j] - X[i][j]) + c2 * r2 * (gbest[j] - X[i][j])
            X[i][j] = X[i][j] + V[i][j]
        if longueur(X[i]) < longueur(pbest[i]):
            pbest[i] = X[i][:]
            if longueur(X[i]) < longueur(gbest):
                gbest = X[i][:]

print("Meilleur chemin :", chemin(gbest))
print("Longueur :", round(longueur(gbest), 2))
