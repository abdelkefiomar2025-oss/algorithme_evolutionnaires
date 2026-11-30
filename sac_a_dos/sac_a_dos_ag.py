# Sac a dos - Algorithme Genetique

import random

poids   = [10, 2, 1, 1, 4, 7, 3, 5]
valeurs = [ 4, 2, 1, 2, 10, 8, 5, 6]
capacite = 15
n = len(poids)

def fitness(x):
    P = sum(poids[i] * x[i] for i in range(n))
    V = sum(valeurs[i] * x[i] for i in range(n))
    if P > capacite:                       # solution non realisable -> fitness 0
        return 0
    return V


def roulette(pop):                         # selection par roulette
    total = sum(fitness(x) for x in pop)
    r = random.uniform(0, total)           # on "lance la bille"
    s = 0
    for x in pop:
        s += fitness(x)                        # chaque individu a une part = sa fitness
        if s >= r:
            return x
    return pop[-1]

TAILLE_POP = 20
NB_GEN = 100
PC, PM = 0.8, 0.1

pop = [[random.randint(0, 1) for i in range(n)] for k in range(TAILLE_POP)]

for gen in range(NB_GEN):
    nouvelle_pop = []
    while len(nouvelle_pop) < TAILLE_POP:
        # selection par roulette
        p1 = roulette(pop)
        p2 = roulette(pop)
        # croisement a 1 point
        if random.random() < PC:
            c = random.randint(1, n - 1)
            e1 = p1[:c] + p2[c:]
            e2 = p2[:c] + p1[c:]
        else:
            e1, e2 = p1[:], p2[:]
        # mutation : inverser un bit
        for e in (e1, e2):
            for i in range(n):
                if random.random() < PM:
                    e[i] = 1 - e[i]
        nouvelle_pop += [e1, e2]
    pop = nouvelle_pop

meilleur = max(pop, key=fitness)
print("Objets pris :", meilleur)
print("Valeur :", fitness(meilleur), "| Poids :", sum(poids[i] * meilleur[i] for i in range(n)))
