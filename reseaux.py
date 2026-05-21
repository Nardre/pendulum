from constantes import *
from math import *
from random import *

class Reseau:
    def __init__(self):
        self.entree = 4
        self.cache = 3
        self.sortie = 1
        self.score = 0
        self.last = -75
        self.poids1 = [[uniform(-1, 1) for _ in range(self.entree)] \
                                       for _ in range(self.cache)]
        self.biais1 = [uniform(-1, 1) for _ in range(self.cache)]
       
        self.poids2 = [[uniform(-1, 1) for _ in range(self.cache)] \
                                       for _ in range(self.sortie)]
        self.biais2 = [uniform(-1, 1) for _ in range(self.sortie)]

    def propagation(self, valeurs):
        resultat = []
        for i in range(self.cache):
            somme = sum(self.poids1[i][j]*valeurs[j] for j in range(self.entree)) + \
                    self.biais1[i]
            # resultat.append(tanh(somme))
            resultat.append(somme)


        sortie = []
        for i in range(self.sortie):
            somme = sum(self.poids2[i][j]*resultat[j] for j in range(self.cache)) + \
                    self.biais2[i]
            sortie.append(tanh(somme))
        return sortie[0]







