#!/bin/python3
import pygame
from pygame.locals import *
from constantes import *
from pendule import *
from fonctionnement import *
from reseaux import *

if __name__=="__main__":
    pygame.init()
    fenetre = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption('Pendulum')
    pygame.key.set_repeat(10, 30)

    n = 100
    generation = 0
    time = 0
    pendules = [Pendule() for _ in range(n)]
    reseaux = [Reseau() for _ in range(n)]

    #auto
    AUTOFPS = USEREVENT + 1
    AUTOTIME = USEREVENT + 2
    pygame.time.set_timer(AUTOFPS, 5)
    pygame.time.set_timer(AUTOTIME, 45)

    for k in range(300*1):  
        updates(pendules)
        mouvements(pendules, reseaux)
        update_scores(pendules, reseaux)
        time += 1
        if time % 300 == 0:
            generation += 1
            genetique(reseaux, 5)
            resets(pendules, reseaux)
            print(generation)

    continuer = True
    while continuer:
        for event in pygame.event.get():    
            if event.type == QUIT:
                continuer = False 
            if event.type == AUTOFPS:
                affichage(fenetre, pendules, reseaux, 20)
            if event.type == AUTOTIME:
                update_scores(pendules, reseaux)
                updates(pendules)
                mouvements(pendules, reseaux)
                time += 1
                if time%300==0:
                    generation += 1
                    genetique(reseaux, 5)
                    reseaux = sorted(reseaux, key = lambda x: x.score, reverse=True)
                    resets(pendules, reseaux)
                    print()
                    print(generation)
                    print([reseaux[i].last for i in range(5)])
                    print(*reseaux[0].poids1, sep='\n')
                    print(*reseaux[0].biais1, sep='\n')
                    print(*reseaux[0].poids2, sep='\n')
                    print(*reseaux[0].biais2, sep='\n')

            if event.type == KEYDOWN : 
                mouvement(pendules[0])
    pygame.quit()

