from class_incendie import *
from class_robot import *
from class_carte import *
from interface import *
from class_simulation import *
from menu import *
from tour_par_tour import *
import pygame
import sys

def creer_carte(fichier: str) -> Carte:
    """
    Crée une instance de la classe Carte à partir d'un fichier.

    Paramètres:
        fichier (str): Chemin vers le fichier contenant la définition de la carte.

    Renvoie:
        Carte: Instance de la classe Carte.
    """
    carte_open = open(fichier, 'r')
    lines = carte_open.readlines()
    carte_text=[]
    for i in range(len(lines)):
        if lines[i] != '\n':
            carte_text.append(lines[i][:-1].split(","))
    return Carte(int(carte_text[1][0].split(' ')[0]), #prend la longueur de la carte fourni dans le texte
              int(carte_text[1][0].split(' ')[1]), #prend la largeur
              int(carte_text[1][0].split(' ')[2]), #prend la taille des cases
              carte_text) #prend le tableau avec les natures


# Création de la carte
carte = creer_carte("cartes/desertOfDeath-20x20.map")

# Initialisation du jeu avec la carte créée

def Jouer():
    """
    Lance le jeu en initialisant Pygame et en affichant le menu principal.

    Paramètres:
        Jeu (Jeu): Instance de la classe Jeu.

    Renvoie:
        None
    """
    pygame.init()
    try:
        window = pygame.display.set_mode((750, 750))
        menu = Menu("Menu principal")
        menu.lancer_menu(window)
    finally:
        print("C EST FINIIIIIIIII")
##        pygame.quit()
##        sys.exit()

# Lancement du jeu
Jouer()
