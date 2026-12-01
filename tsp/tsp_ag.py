import random, math

n = int(input("Nombre de villes : "))
villes = [(random.randint(0, 100), random.randint(0, 100)) for i in range(n)]

def dist(a, b):
    return math.sqrt((villes[a][0] - villes[b][0])**2 + (villes[a][1] - villes[b][1])**2)

def longueur(chemin):
    L = 0
    for i in range(n):
        L += dist(chemin[i], chemin[(i + 1) % n])
    return L

def fitness(chemin):
    return 1 / longueur(chemin)

def roulette(pop):                         # selection par roulette
    total = sum(fitness(x) for x in pop)
    r = random.uniform(0, total)
    s = 0
    for x in pop:
        s += fitness(x)
        if s >= r:
            return x
    return pop[-1]

Taille_Pop = 50
Nb_Gen = 200
PM = 0.1                                   # probabilite de mutation

# 1) population initiale : permutations aleatoires
pop = [random.sample(range(n), n) for i in range(Taille_Pop)]

for gen in range(Nb_Gen):
    nouvelle_pop = []
    for k in range(Taille_Pop):
        # 2) selection par roulette
        p1 = roulette(pop)
        p2 = roulette(pop)
        # 3) croisement : debut de p1 + villes manquantes dans l'ordre de p2
        c = random.randint(1, n - 1)
        enfant = p1[:c] + [v for v in p2 if v not in p1[:c]]
        # 4) mutation : echange de 2 villes
        if random.random() < PM:
            i, j = random.sample(range(n), 2)
            enfant[i], enfant[j] = enfant[j], enfant[i]
        nouvelle_pop.append(enfant)
    pop = nouvelle_pop

meilleur = min(pop, key=longueur)
print("Meilleur chemin :", meilleur)
print("Longueur :", round(longueur(meilleur), 2))
