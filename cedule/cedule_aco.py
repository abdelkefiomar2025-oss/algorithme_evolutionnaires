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
nb_unites = len(capacites)
nb_intervalles = len(demande)

def reserves(choix):
    res = []
    for i in range(nb_intervalles):
        perdue = 0
        for j in range(nb_unites):
            if options[j][choix[j]][i] == "1":
                perdue += capacites[j]
        res.append(total - perdue - demande[i])
    return res

def adaptation(choix):
    return max(0, min(reserves(choix)))

def choisir(candidats, attractions):
    if sum(attractions) == 0:
        return random.choice(candidats)
    return random.choices(candidats, weights=attractions)[0]


#Construction d'une solution par une fourmi
def construire_planning(pheromone, alpha, beta):
    choix = []
    charges = [0] * nb_intervalles
    for i in range(nb_unites):
        attractions = []
        for j in range(len(options[i])):
            motif = options[i][j]
            futures = []
            for k in range(nb_intervalles):
                perte = capacites[i] if motif[k] == "1" else 0
                futures.append(total - (charges[k] + perte) - demande[k])
            visibilite = max(min(futures), 0) + 1
            # attirance = pheromone^alpha * visibilite^beta
            attractions.append((pheromone[i][j] ** alpha) * (visibilite ** beta))
        o = choisir(list(range(len(options[i]))), attractions)
        choix.append(o)
        for k in range(nb_intervalles):
            if options[i][o][k] == "1":
                charges[k] += capacites[i]
    return choix


#Colonie de fourmis
# alpha : poids de la pheromone, beta : poids de la visibilite, rho : taux d'evaporation
def colonie_de_fourmis(nb_fourmis=40, iterations=100, alpha=1.0, beta=2.0, rho=0.1):
    pheromone = [[0.0] * len(options[u]) for u in range(nb_unites)]
    meilleur = None
    meilleure_valeur = -1

    for it in range(iterations):
        # 1. chaque fourmi construit un planning complet
        plannings = [construire_planning(pheromone, alpha, beta) for _ in range(nb_fourmis)]

        # 2. evaporation : on diminue toute la pheromone de la proportion rho
        for u in range(nb_unites):
            for o in range(len(options[u])):
                pheromone[u][o] *= (1 - rho)

        # 3. depot : chaque fourmi renforce les motifs qu'elle a choisis,
        #    d'autant plus que son planning est bon
        for choix in plannings:
            f = adaptation(choix)
            if f > meilleure_valeur:
                meilleure_valeur = f
                meilleur = choix[:]
            depot = f / max(meilleure_valeur, 1)
            for u in range(nb_unites):
                pheromone[u][choix[u]] += depot

        if it % 10 == 0:
            print("iteration", it, "meilleure reserve", meilleure_valeur)
    return meilleur


if __name__ == "__main__":
    choix = colonie_de_fourmis()
    print()
    print("planning :", " ".join(options[u][choix[u]] for u in range(nb_unites)))
    print("reserves par intervalle :", reserves(choix))
    print("performance :", adaptation(choix))