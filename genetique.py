from math import *
from random import *
from copy import deepcopy
from constantes import *

def score(pendule):
    if (pendule.theta-pi) < 0.10:
        pendule.dt += 0.1
    else:
        pendule.dt = 1
    return sin(pendule.theta - pi/2)*pendule.dt 

def mutation(reseau):
    minimum = 300
    maximum = 3400
    k = 1 - reseau.last/maximum
    maxi = 30
    for i in range(reseau.cache):
        for j in range(reseau.entree):
            reseau.poids1[i][j] += uniform(-k, k) 
            reseau.poids1[i][j] = min(reseau.poids1[i][j], maxi)
            reseau.poids1[i][j] = max(reseau.poids1[i][j], -maxi)

    for i in range(reseau.cache):
        reseau.biais1[i] += uniform(-k, k)
        reseau.biais1[i] = min(reseau.biais1[i], maxi)
        reseau.biais1[i] = max(reseau.biais1[i], -maxi)

    for i in range(reseau.sortie):
        for j in range(reseau.cache):
            reseau.poids2[i][j] += uniform(-k, k) 
            reseau.poids2[i][j] = min(reseau.poids2[i][j], maxi)
            reseau.poids2[i][j] = max(reseau.poids2[i][j], -maxi)

    for i in range(reseau.sortie):
        reseau.biais2[i] += uniform(-k, k)
        reseau.biais2[i] = min(reseau.biais2[i], maxi)
        reseau.biais2[i] = max(reseau.biais2[i], -maxi)

def genetique(reseaux, k):
    n = len(reseaux)
    reseaux = sorted(reseaux, key = lambda x: x.score, reverse=True)
    print([reseaux[i].score for i in range(5)])

    for i in range(k, n):
        copie(reseaux[i%k], reseaux[i])
        reseaux[i].last = reseaux[i%k].score
        reseaux[i%k].last = reseaux[i%k].score

    for i in range(k, n):
        mutation(reseaux[i])

def copie(reseau1, reseau2):
    reseau2.poids1 = deepcopy(reseau1.poids1)
    reseau2.poids2 = deepcopy(reseau1.poids2)
    reseau2.biais1 = deepcopy(reseau1.biais1)
    reseau2.biais2 = deepcopy(reseau1.biais2)
