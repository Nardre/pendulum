from constantes import *
from math import *
from random import *

class Pendule:
    def __init__(self):
        self.length = LENGTH
        self.color = blue
        self.masse = MASSE
        self.frottement = 0.5
        self.k = 0.04

        self.ancre = [WIDTH//2, HEIGHT//2]
        self.vitesse = 0
        self.theta = 0
        self.acceleration_chariot = 0
        self.vitesse_chariot = 0
        self.dt = 1

    def reset(self):
        self.ancre = [randint(300, WIDTH-300), HEIGHT//2]
        self.vitesse = 0
        self.theta = 0
        self.acceleration_chariot = 0
        self.vitesse_chariot = 0
        self.dt = 1

    def get_bout(self):
        x_ancre, y_ancre = self.ancre
        x_bout = x_ancre + sin(self.theta)*self.length
        y_bout = y_ancre + cos(self.theta)*self.length
        return [x_bout, y_bout]

    def get_acceleration(self):
        return - (G * sin(self.theta) + \
                  self.acceleration_chariot*cos(self.theta)) \
                  / self.length

    def update(self):
        self.vitesse += self.get_acceleration() - self.k*self.vitesse
        self.theta = (self.theta + self.vitesse) % (2*pi)

    def update_chariot(self):
        self.vitesse_chariot += self.acceleration_chariot - \
                                self.frottement*self.vitesse_chariot  
        self.ancre[0] += self.vitesse_chariot

        if self.ancre[0]>WIDTH-300:
            self.ancre[0] = WIDTH-300
        if self.ancre[0]<300:
            self.ancre[0] = 300
        self.acceleration_chariot = 0


