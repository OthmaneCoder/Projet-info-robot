from tkinter import *
from time import *
#from Menu import *

class Incendie:
    def __init__(self, carte, position: tuple, eau_necess: int):
        """
        Initialise un incendie avec une position et une quantité d'eau nécessaire pour l'éteindre.

        Paramètres:
            carte (Carte): Instance de la classe Carte représentant la carte du jeu.
            position (tuple): Position de l'incendie sous forme de coordonnées (x, y).
            eau_necess (int): Quantité d'eau nécessaire pour éteindre l'incendie.

        Renvoie:
            None
        """
        self.position = position
        self.eau_necess = eau_necess

    def __str__(self) -> str:
        """
        Renvoie une représentation sous forme de chaîne de caractères de l'incendie.

        Renvoie:
            str: Représentation de l'incendie.
        """
        return f"pos: {self.position}, eau: {self.eau_necess}"

    def eteindre(self, carte, eau_utilise: int):
        """
        Réduit l'eau nécessaire pour éteindre l'incendie et vérifie si l'incendie est éteint.

        Paramètres:
            carte (Carte): Instance de la classe Carte représentant la carte du jeu.
            eau_utilise (int): Quantité d'eau utilisée pour éteindre l'incendie.

        Renvoie:
            int ou Incendie: Renvoie 0 si l'incendie est éteint, sinon renvoie l'instance actuelle de l'incendie.
        """
        self.eau_necess -= eau_utilise
        if self.eau_necess <= 0:
            if len(carte.incendies) == 1:
                carte.incendies_eteints = True
                #time.sleep(5)
                #Menu2 = Menu("Menu principal")
                #Menu2.lancermenu()
            del carte.incendies[self.position]
            return 0  # L'incendie est éteint
        else:
            return self
