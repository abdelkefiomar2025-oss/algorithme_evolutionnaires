import random

capacites = [20, 15, 35, 40, 15, 15, 10]
demande = [80, 90, 65, 70]
options = [
    ["1100", "0110", "0011"],
    ["1100", "0110", "0011"],
    ["1000", "0100", "0010", "0001"],
    ["1000", "0100", "0010", "0001"],
    ["1000", "0100", "0010", "0001"],
    ["1000", "0100", "0010", "0001"],
    ["1000", "0100", "0010", "0001"],
]
total = sum(capacites)

def decoder(position):
    choix = []
    for u in range(7):
        choix.append(int(position[u]))
    return choix

def evaluer(position):
    choix = decoder(position)
    plus_petite = 1000
    for k in range(4):
        perdue = 0
        for u in range(7):
            motif = options[u][choix[u]]
            if motif[k] == "1":
                perdue = perdue + capacites[u]
        reserve = total - perdue - demande[k]
        if reserve < plus_petite:
            plus_petite = reserve
    if plus_petite < 0:
        plus_petite = 0
    return plus_petite


#Parametres
nb_particules = 30
iterations = 100
w = 0.7     # inertie
c1 = 1.5
c2 = 1.5

#1. Initialisation
positions = []
vitesses = []
for i in range(nb_particules):
    pos = []
    vit = []
    for u in range(7):
        nb_motifs = len(options[u])
        pos.append(random.uniform(0, nb_motifs - 0.001))
        vit.append(0)
    positions.append(pos)
    vitesses.append(vit)

#2. pbest et gbest de depart
pbest = []
pbest_val = []
for i in range(nb_particules):
    pbest.append(list(positions[i]))
    pbest_val.append(evaluer(positions[i]))

gbest = list(pbest[0])
gbest_val = pbest_val[0]
for i in range(nb_particules):
    if pbest_val[i] > gbest_val:
        gbest = list(pbest[i])
        gbest_val = pbest_val[i]

#3. Boucle principale
for it in range(iterations):
    for i in range(nb_particules):
        for u in range(7):
            r1 = random.random()
            r2 = random.random()

            # nouvelle vitesse
            vitesses[i][u] = (w * vitesses[i][u]
                              + c1 * r1 * (pbest[i][u] - positions[i][u])
                              + c2 * r2 * (gbest[u] - positions[i][u]))

            # nouvelle position
            positions[i][u] = positions[i][u] + vitesses[i][u]

            nb_motifs = len(options[u])
            if positions[i][u] < 0:
                positions[i][u] = 0
            if positions[i][u] > nb_motifs - 0.001:
                positions[i][u] = nb_motifs - 0.001

        # on evalue la nouvelle position
        valeur = evaluer(positions[i])

        # si elle est meilleure que le pbest, on le remplace
        if valeur > pbest_val[i]:
            pbest_val[i] = valeur
            pbest[i] = list(positions[i])

        # si elle est meilleure que le gbest, on le remplace aussi
        if valeur > gbest_val:
            gbest_val = valeur
            gbest = list(positions[i])

    if it % 10 == 0:
        print("iteration", it, "meilleure reserve", gbest_val)

#4. Resultat
choix = decoder(gbest)
planning = []
for u in range(7):
    planning.append(options[u][choix[u]])
print()
print("planning :", " ".join(planning))
print("performance :", gbest_val)