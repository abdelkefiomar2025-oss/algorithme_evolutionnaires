# Voyageur de commerce (TSP) - ACO (colonie de fourmis)
import random, math

n = int(input("Nombre de villes : "))
villes = [(random.randint(0, 100), random.randint(0, 100)) for i in range(n)]

def dist(a, b):
    return math.sqrt((villes[a][0] - villes[b][0])**2 + (villes[a][1] - villes[b][1])**2) + 0.0001

def longueur(c):
    return sum(dist(c[i], c[(i + 1) % n]) for i in range(n))

NB_FOURMIS = 20
NB_ITER = 100
alpha, beta = 1, 2                         # poids pheromone / poids visibilite
rho = 0.5                                  # evaporation
Q = 100

tau = [[1.0] * n for i in range(n)]        # pheromones initiales
meilleur, Lmeilleur = None, float("inf")

for it in range(NB_ITER):
    chemins = []
    for f in range(NB_FOURMIS):
        c = [random.randint(0, n - 1)]     # ville de depart aleatoire
        while len(c) < n:
            i = c[-1]
            candidats = [j for j in range(n) if j not in c]
            # proba(i->j) proportionnelle a tau^alpha * (1/d)^beta
            poids = [tau[i][j]**alpha * (1 / dist(i, j))**beta for j in candidats]
            c.append(random.choices(candidats, weights=poids)[0])
        chemins.append(c)
        if longueur(c) < Lmeilleur:
            meilleur, Lmeilleur = c, longueur(c)
    # evaporation
    for i in range(n):
        for j in range(n):
            tau[i][j] *= (1 - rho)
    # depot : chaque fourmi depose Q/L sur ses aretes
    for c in chemins:
        L = longueur(c)
        for k in range(n):
            a, b = c[k], c[(k + 1) % n]
            tau[a][b] += Q / L
            tau[b][a] += Q / L

print("Meilleur chemin :", meilleur)
print("Longueur :", round(Lmeilleur, 2))
