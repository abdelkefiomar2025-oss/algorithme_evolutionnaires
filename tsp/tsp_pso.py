# Voyageur de commerce (TSP) - PSO (essaim de particules)
# Codage "random key" : chaque particule = n reels, on trie les villes selon ces reels -> chemin
import random, math

n = int(input("Nombre de villes : "))
villes = [(random.randint(0, 100), random.randint(0, 100)) for i in range(n)]

def dist(a, b):
    return math.sqrt((villes[a][0] - villes[b][0])**2 + (villes[a][1] - villes[b][1])**2)

def chemin(x):                             # decodage position -> chemin
    return sorted(range(n), key=lambda i: x[i])

def longueur(x):
    c = chemin(x)
    return sum(dist(c[i], c[(i + 1) % n]) for i in range(n))

NB_PART = 30
NB_ITER = 200
w, c1, c2 = 0.7, 1.5, 1.5                  # inertie, coef. cognitif, coef. social

X = [[random.random() for j in range(n)] for i in range(NB_PART)]   # positions
V = [[0.0] * n for i in range(NB_PART)]                             # vitesses
pbest = [x[:] for x in X]                                           # meilleur perso
gbest = min(X, key=longueur)[:]                                     # meilleur global

for it in range(NB_ITER):
    for i in range(NB_PART):
        for j in range(n):
            r1, r2 = random.random(), random.random()
            # mise a jour de la vitesse puis de la position
            V[i][j] = w * V[i][j] + c1 * r1 * (pbest[i][j] - X[i][j]) + c2 * r2 * (gbest[j] - X[i][j])
            X[i][j] = X[i][j] + V[i][j]
        if longueur(X[i]) < longueur(pbest[i]):
            pbest[i] = X[i][:]
            if longueur(X[i]) < longueur(gbest):
                gbest = X[i][:]

print("Meilleur chemin :", chemin(gbest))
print("Longueur :", round(longueur(gbest), 2))
