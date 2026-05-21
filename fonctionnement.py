import pygame
from pygame.locals import *
from constantes import *
from genetique import *
from math import *

def affichage(fenetre, pendules, reseaux, k):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

    fenetre.fill(black)
    pygame.draw.line(fenetre, yellow, (300, HEIGHT//2), \
                                      (WIDTH-300, HEIGHT//2), width=1)
    n = len(pendules)
    alpha = 60
    for i in range(1, k):
        pendule = pendules[i]
        pygame.draw.line(overlay, (127, 127, 127, alpha), \
                         pendule.ancre, pendule.get_bout(), width=3)
        pygame.draw.circle(overlay, (255, 0, 0, alpha), \
                        pendule.ancre, 5, 5)
        pygame.draw.circle(overlay, (0, 0, 255, alpha), pendule.get_bout(), 5, 5)

    pendule = pendules[0]
    pygame.draw.line(overlay, (127, 127, 127, 255), \
                     pendule.ancre, pendule.get_bout(), width=3)
    pygame.draw.circle(overlay, (255, 0, 0, 255), \
                    pendule.ancre, 5, 5)
    pygame.draw.circle(overlay, (0, 0, 255, 255), pendule.get_bout(), 5, 5)

    reseau = reseaux[0]
    for i in range(reseau.cache):
        for j in range(reseau.entree):
            pygame.draw.line(overlay, \
                    (127, 127, 127, min((abs(reseau.poids1[i][j])/10)*255, 255)), \
                             (50, 50+20*j), (70, 60+20*i), width=2)

    for i in range(reseau.sortie):
        for j in range(reseau.cache):
            pygame.draw.line(overlay, (127, 127, 127, \
                             min((abs(reseau.poids1[i][j])/10)*255, 255)), \
                             (70, 60+20*j), (90, 80+20*i), width=2)

    pygame.draw.circle(overlay, (255, 255, 255, 255), (50, 50), 3)
    pygame.draw.circle(overlay, (255, 255, 255, 255), (50, 70), 3)
    pygame.draw.circle(overlay, (255, 255, 255, 255), (50, 90), 3)
    pygame.draw.circle(overlay, (255, 255, 255, 255), (50, 110), 3)

    pygame.draw.circle(overlay, (0, 255, 0, 255), (70, 60), 3)
    pygame.draw.circle(overlay, (0, 255, 0, 255), (70, 80), 3)
    pygame.draw.circle(overlay, (0, 255, 0, 255), (70, 100), 3)

    pygame.draw.circle(overlay, (255, 0, 0, 255), (90, 80), 3)


    fenetre.blit(overlay, (0, 0))
    pygame.display.flip()
    
def updates(pendules):
    for pendule in pendules:
        pendule.update()
        pendule.update_chariot()

def mouvement(pendule):
    keys = pygame.key.get_pressed()
    k = 6
    if keys[K_LEFT] and pendule.ancre[0]>300:
        pendule.acceleration_chariot = -k/pendule.masse
    elif keys[K_RIGHT] and pendule.ancre[0]<WIDTH-300:
        pendule.acceleration_chariot = k/pendule.masse

def mouvements(pendules, reseaux):
    k = 6
    li = [0, 0, 0, 0]
    for i in range(len(pendules)):
        li[0] = max(li[0], pendules[i].theta)
        li[1] = max(li[1], pendules[i].vitesse)
        li[2] = max(li[2], pendules[i].ancre[0])
        li[3] = max(li[3], pendules[i].vitesse_chariot)
        valeurs = [(pendules[i].theta - pi)/pi, pendules[i].vitesse/0.8, \
                   (pendules[i].ancre[0] - WIDTH//2) / (WIDTH//2), \
                   pendules[i].vitesse_chariot / 12]

        mouvement = reseaux[i].propagation(valeurs)

        if mouvement>0 and pendules[i].ancre[0]<WIDTH-300: 
            pendules[i].acceleration_chariot = k*mouvement/pendules[i].masse

        if mouvement<0 and pendules[i].ancre[0]>300: 
            pendules[i].acceleration_chariot = k*mouvement/pendules[i].masse
    #print(li)

def update_scores(pendules, reseaux):
    n = len(pendules)
    for i in range(n):
        reseaux[i].score += score(pendules[i])

def resets(pendules, reseaux):
    for pendule in pendules:
        pendule.reset()
    for reseau in reseaux:
        reseau.score = 0

