import random
import math


def fonction_objectif(x, y):
    return x ** 2 - 10 * math.cos(2 * math.pi * x) + y ** 2 - 10 * math.cos(2 * math.pi * y) + 20


def limiter(valeur, minimum, maximum):
    return max(minimum, min(maximum, valeur))

nombre_particules = 50
nombre_iterations = 100
inertie_minimale = 0.4
inertie_maximale = 0.9
coefficient_personnel = random.uniform(0, 3)
coefficient_social = random.uniform(0, 3)
position_minimale = -5.12
position_maximale = 5.12
vitesse_minimale = -1.0
vitesse_maximale = 1.0

x = [random.uniform(position_minimale, position_maximale) for particule in range(nombre_particules)]
y = [random.uniform(position_minimale, position_maximale) for particule in range(nombre_particules)]
vitesse_x = [random.uniform(vitesse_minimale, vitesse_maximale) for particule in range(nombre_particules)]
vitesse_y = [random.uniform(vitesse_minimale, vitesse_maximale) for particule in range(nombre_particules)]

pbest_x = x[:]
pbest_y = y[:]
pbest_valeur = [fonction_objectif(x[particule], y[particule]) for particule in range(nombre_particules)]

meilleure_particule = pbest_valeur.index(min(pbest_valeur))
gbest_x = pbest_x[meilleure_particule]
gbest_y = pbest_y[meilleure_particule]

for iteration in range(nombre_iterations):
    inertie = inertie_minimale + (inertie_maximale - inertie_minimale) * (iteration / nombre_iterations)

    for particule in range(nombre_particules):
        hasard1 = random.random()
        hasard2 = random.random()

        nouvelle_vitesse_x = (inertie * vitesse_x[particule]
                              + coefficient_personnel * hasard1 * (pbest_x[particule] - x[particule])
                              + coefficient_social * hasard2 * (gbest_x - x[particule]))
        nouvelle_vitesse_y = (inertie * vitesse_y[particule]
                              + coefficient_personnel * hasard1 * (pbest_y[particule] - y[particule])
                              + coefficient_social * hasard2 * (gbest_y - y[particule]))

        vitesse_x[particule] = limiter(nouvelle_vitesse_x, vitesse_minimale, vitesse_maximale)
        vitesse_y[particule] = limiter(nouvelle_vitesse_y, vitesse_minimale, vitesse_maximale)

        x[particule] = limiter(x[particule] + vitesse_x[particule], position_minimale, position_maximale)
        y[particule] = limiter(y[particule] + vitesse_y[particule], position_minimale, position_maximale)

        valeur_actuelle = fonction_objectif(x[particule], y[particule])
        if valeur_actuelle < pbest_valeur[particule]:
            pbest_x[particule] = x[particule]
            pbest_y[particule] = y[particule]
            pbest_valeur[particule] = valeur_actuelle

    meilleure_particule = pbest_valeur.index(min(pbest_valeur))
    gbest_x = pbest_x[meilleure_particule]
    gbest_y = pbest_y[meilleure_particule]

    if iteration % 10 == 0:
        print("iteration", iteration, "-> meilleure valeur :", round(fonction_objectif(gbest_x, gbest_y), 4))

print()
print("meilleure solution trouvee : x =", round(gbest_x, 4), "| y =", round(gbest_y, 4))
print("meilleure valeur trouvee :", round(fonction_objectif(gbest_x, gbest_y), 4))