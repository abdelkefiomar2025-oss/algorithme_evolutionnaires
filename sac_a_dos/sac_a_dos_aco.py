# Sac a dos - ACO
# chaque fourmi ajoute des objets un par un tant qu'il reste de la place
import random

poids   = [12, 2, 1, 1, 4, 7, 3, 5]
valeurs = [ 4, 2, 1, 2, 10, 8, 5, 6]
CAPACITE = 15
n = len(poids)

NB_FOURMIS = 10
NB_ITER = 50
alpha, beta = 1, 2
rho = 0.5

tau = [1.0] * n                            # pheromone sur chaque objet
eta = [valeurs[i] / poids[i] for i in range(n)]   # visibilite = valeur/poids
meilleur, Vmeilleur = None, 0

for it in range(NB_ITER):
    solutions = []
    for f in range(NB_FOURMIS):
        x = [0] * n
        place = CAPACITE
        while True:
            candidats = [i for i in range(n) if x[i] == 0 and poids[i] <= place]
            if not candidats:
                break
            p = [tau[i]**alpha * eta[i]**beta for i in candidats]
            i = random.choices(candidats, weights=p)[0]
            x[i] = 1
            place -= poids[i]
        V = sum(valeurs[i] * x[i] for i in range(n))
        solutions.append((x, V))
        if V > Vmeilleur:
            meilleur, Vmeilleur = x, V
    # evaporation
    for i in range(n):
        tau[i] *= (1 - rho)
    # depot : proportionnel a la valeur obtenue
    for x, V in solutions:
        for i in range(n):
            if x[i] == 1:
                tau[i] += V / 100

print("Objets pris :", meilleur)
print("Valeur :", Vmeilleur, "| Poids :", sum(poids[i] * meilleur[i] for i in range(n)))
