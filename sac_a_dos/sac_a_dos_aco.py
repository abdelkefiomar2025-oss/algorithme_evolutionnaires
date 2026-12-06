import random
import numpy as np

# Données du problème : poids et valeurs des objets
poids = [12, 7, 11, 8, 9, 6, 14, 5, 10, 4]
valeurs = [24, 13, 23, 15, 16, 11, 28, 8, 19, 6]
capacite = 40

# Phéromones sur les objets (initialisation des niveaux de phéromones)
pheromone_objets = np.ones(len(poids)) / 10

# Paramètres de l'algorithme ACO (Ant Colony Optimization)
num_ants = 20
taux_evaporation = 0.5
depot_pheromones = 1.0
alpha = 1.0
beta = 2.0

# Fonction pour calculer la valeur totale d'un sac
def calculer_valeur_totale(sac):
    valeur = 0
    for objet in sac:
        valeur += valeurs[objet]
    return valeur

# Fonction pour calculer le poids total d'un sac
def calculer_poids_total(sac):
    total = 0
    for objet in sac:
        total += poids[objet]
    return total

# Fonction pour remplir le sac d'une fourmi
def tour_de_fourmi():
    sac = []
    pris = set()
    capacite_restante = capacite

    candidats = chercher_candidats(pris, capacite_restante)
    while len(candidats) > 0:
        probabilites = calculer_probabilites(candidats)
        prochain_objet = choisir_prochain_objet(probabilites)
        pris.add(prochain_objet)
        sac.append(prochain_objet)
        capacite_restante -= poids[prochain_objet]
        candidats = chercher_candidats(pris, capacite_restante)

    return sac

# Fonction pour trouver les objets non pris qui rentrent encore dans le sac
def chercher_candidats(pris, capacite_restante):
    candidats = []
    for objet in range(len(poids)):
        if objet not in pris and poids[objet] <= capacite_restante:
            candidats.append(objet)
    return candidats

# Fonction pour calculer les probabilités de choisir chaque objet candidat
def calculer_probabilites(candidats):
    probabilites = []

    for objet in candidats:
        pheromone = pheromone_objets[objet]
        visibilite = valeurs[objet] / poids[objet]
        probabilite = (pheromone ** alpha) * (visibilite ** beta)
        probabilites.append((objet, probabilite))

    total_prob = sum(prob for _, prob in probabilites)
    probabilites = [(objet, prob / total_prob) for objet, prob in probabilites]

    return probabilites

# Fonction pour choisir le prochain objet en fonction des probabilités
def choisir_prochain_objet(probabilites):
    rand = random.random()
    prob_cumulative = 0

    for objet, prob in probabilites:
        prob_cumulative += prob
        if rand <= prob_cumulative:
            return objet

    return probabilites[-1][0]

# Fonction pour mettre à jour les niveaux de phéromones sur les objets
def mettre_a_jour_pheromones(sacs):
    for i in range(len(pheromone_objets)):
        pheromone_objets[i] *= taux_evaporation

    for sac in sacs:
        valeur = calculer_valeur_totale(sac)
        for objet in sac:
            pheromone_objets[objet] += depot_pheromones * valeur / sum(valeurs)

# Fonction principale de l'ACO pour trouver le meilleur sac
def colonie_de_fourmis(nb_fourmis, nb_iterations):
    meilleur_sac = None
    meilleure_valeur = 0

    for iteration in range(nb_iterations):
        sacs_fourmis = [tour_de_fourmi() for _ in range(nb_fourmis)]
        mettre_a_jour_pheromones(sacs_fourmis)

        meilleur_sac_actuel = max(sacs_fourmis, key=lambda sac: calculer_valeur_totale(sac))
        meilleure_valeur_actuelle = calculer_valeur_totale(meilleur_sac_actuel)

        if meilleure_valeur_actuelle > meilleure_valeur:
            meilleur_sac = meilleur_sac_actuel
            meilleure_valeur = meilleure_valeur_actuelle

    return meilleur_sac

# Paramètres de l'ACO
nb_iterations_aco = 100

# Appliquer l'Algorithme de Colonie de Fourmis (ACO)
sac_final = colonie_de_fourmis(num_ants, nb_iterations_aco)

# Afficher les résultats
print("Meilleur Sac:", sac_final)
print("Poids Total:", calculer_poids_total(sac_final))
print("Valeur Totale:", calculer_valeur_totale(sac_final))
