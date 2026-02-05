from class_robot import *
from class_carte import *
from tour_par_tour import *
from time import *
import pygame
import traceback
from pygame.locals import *
from random import *


def afficher_feu(fenetre, carte, compte_boucle:int):
    """
    Affiche les incendies sur la carte.

    Paramètres:
        fenetre (pygame.Surface): La fenêtre Pygame où afficher les incendies.
        carte (Carte): Instance de la classe Carte.
        compte_boucle (int): Compteur de boucles pour l'animation des incendies.
    """
    tab_feu = carte.tableau_feu()
    if compte_boucle % 2 == 0:
        feu = pygame.image.load("images/feu/feu.png").convert_alpha()
    else:
        feu = pygame.image.load("images/feu/feu_reversed.png").convert_alpha()
    for i in range(len(tab_feu)):
        for j in range(len(tab_feu[i])):
            if tab_feu[j][i] != 0 :
                image_reduite = pygame.transform.scale(feu,(750//carte.x,750//carte.y))
                fenetre.blit(image_reduite,(i*750//carte.x,j*750//carte.y))

  
def afficher_robot(fenetre, carte, tab_simulations = []):
    """
    Affiche les robots sur la carte.

    Paramètres:
        fenetre (pygame.Surface): La fenêtre Pygame où afficher les robots.
        carte (Carte): Instance de la classe Carte.
        tab_simulations (list): Tableau des actions de toutes la simulation en cours.
                                Si vide, affiche le tableau des robots de la carte.
    """
    tab_robot = carte.tableau_robot()
    drone = pygame.image.load("images/robot/drone.png").convert_alpha()
    roues = pygame.image.load("images/robot/roues.png").convert_alpha()
    chenilles = pygame.image.load("images/robot/chenilles.png").convert_alpha()
    pattes = pygame.image.load("images/robot/pattes.png").convert_alpha()
    if tab_simulations == []:
        tab_simulations = tab_robot
    for i in range(len(tab_simulations)):
        for j in range(len(tab_simulations[i])):
            case1 = tab_simulations[j][i]
            if case1 != [0]:
                for robot in case1:
                    if robot.nom == 'DRONE' :
                        image = drone
                    elif robot.nom == 'ROUES':
                        image = roues
                    elif robot.nom == 'CHENILLES':
                        image = chenilles
                    elif robot.nom == 'PATTES':
                        image = pattes
                    image_reduite = pygame.transform.scale(image,(750//carte.x,750//carte.y))
                    fenetre.blit(image_reduite,(i*750//carte.x,j*750//carte.y))

    
def afficher_nature(fenetre, carte):
    """
    Affiche les différentes natures de terrain sur la carte.

    Paramètres:
        fenetre (pygame.Surface): La fenêtre Pygame où afficher la nature des terrains.
        carte (Carte): Instance de la classe Carte.
    """
    tab = carte.tableau()
    terrain_libre = pygame.image.load("images/nature/terrain_libre.jpeg").convert()
    roche = pygame.image.load("images/nature/roche.jpeg").convert()
    eau = pygame.image.load("images/nature/eau.jpeg").convert()
    foret = pygame.image.load("images/nature/forêt.jpeg").convert()
    habitat = pygame.image.load("images/nature/habitat.jpeg").convert()
    for i in range(len(tab)):
        for j in range(len(tab[i])):
            if tab[j][i]=='TERRAIN_LIBRE':
                image = terrain_libre
            elif tab[j][i]=='ROCHE':
                image = roche
            elif tab[j][i]=='EAU':
                image = eau
            elif tab[j][i]=='FORET':
                image = foret
            elif tab[j][i]=='HABITAT':
                image = habitat
            image_reduite = pygame.transform.scale(image,(750//carte.x+1,750//carte.y+1))
            fenetre.blit(image_reduite,(i*750//carte.x,j*750//carte.y))


def nombre_feu(tab_feu:list) -> int:
    """
    Compte le nombre de cases en feu sur la carte.

    Paramètres:
        tab_feu (list): Tableau des feux.

    Renvoie:
        int: Nombre de cases en feu.
    """
    nb = 0
    for i in range(len(tab_feu)):
        for j in range(len(tab_feu[i])):
            if tab_feu[i][j]!= 0:
                nb += 1
    return nb


def est_fini(carte) -> bool:
    """
    Vérifie si tous les incendies sont éteints sur la carte.

    Paramètres:
        carte (Carte): Instance de la classe Carte.

    Renvoie:
        bool: True si tous les incendies sont éteints, False sinon.
    """
    for ligne in carte.tableau_feu():
        if ligne != 0:
            return False
    return True

def pause_jeu(carte, fenetre):
    pause = 1
    while pause:
        pause_button = pygame.image.load("images/pause_debut.png").convert_alpha()
        pause_reduit = pygame.transform.scale(pause_button,(1500//carte.x, 1500//carte.y))
        fenetre.blit(pause_reduit,(280, 280))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type==KEYDOWN:
                if event.key == K_SPACE:
                    pause = 0
                    pause_button = pygame.image.load("images/pause_fin.png").convert_alpha()
                    pause_reduit = pygame.transform.scale(pause_button,(2500//carte.x, 2500//carte.y))
                    fenetre.blit(pause_reduit,(215, 215))
                    
def interface_fct(carte, simulations):
    """
    Interface graphique principale pour lancer et gérer les simulations.

    Paramètres:
        carte (Carte): Instance de la classe Carte.
        simulations (Simulation): Instance de la classe Simulation.
    """
    pygame.init()
    clock = pygame.time.Clock()
    try:
        fenetre = pygame.display.set_mode((750,750))
        fenetre.fill((255, 255, 255))
        continuer = 1
        pause = 0
        compte_boucle = 0
        afficher_nature(fenetre, carte)
        afficher_robot(fenetre, carte)
        afficher_feu(fenetre, carte, compte_boucle)
        pygame.display.flip()
        tab_simulations = simulations.tableau_actions()
        tab_robot = carte.tableau_robot()
        while continuer :
            compte_boucle += 1
            
            tab_actions = []  # contiendra la première action de chaque robot
            for j in range(len(tab_simulations)):  # pour tous les robots
                if tab_simulations[j][2] != []:  # si il reste des actions pour ce robot / évite pb indices
                    tab_actions.append([tab_simulations[j][0], tab_simulations[j][1], tab_simulations[j][2][0]])
                else:  # sinon renvoit un tableau vide pour l'action de ce tour
                    tab_actions.append([tab_simulations[j][0], tab_simulations[j][1], []])
            tab_robot, tab_actions, tab_simulations, continuer = simulations.simulate_next_step(tab_actions, tab_simulations, tab_robot)  # lance une simulation et met les modifications dans les variables
            afficher_nature(fenetre, carte)
            afficher_feu(fenetre, carte, compte_boucle)
            afficher_robot(fenetre, carte, tab_robot)
            for i in range(len(tab_actions)):
                tab_simulations[i][1] = tab_actions[i][1]  # met les nouveaux coordonnées

            for event in pygame.event.get():
                if event.type == QUIT:
                    continuer = 0
                elif event.type==KEYDOWN:
                    if event.key == K_ESCAPE:
                        continuer = 0
                    if event.key == K_SPACE:
                        pause_jeu(carte, fenetre)

            clock.tick(60)
            pygame.display.flip()
    except:
        traceback.print_exc()


def interface_fct_instructions(carte, vent):
    """
    Fonction centralisant les affichages et l'exécution des instructions fournis par le joueur.
    
    Paramètres:
        carte (Carte): Instance de la classe Carte.
        vent (bool): True si le joueur a choisi de jouer avec du vent. False sinon.
    """
    pygame.init()
    clock = pygame.time.Clock()
    try:
        t_carte_affichage = 750
        taille_case = t_carte_affichage//carte.x
        fenetre = pygame.display.set_mode((t_carte_affichage,t_carte_affichage))
        fenetre.fill((255, 255, 255))
        continuer = 1
        compte_boucle = 0
        afficher_nature(fenetre, carte)
        afficher_robot(fenetre, carte)
        afficher_feu(fenetre, carte, compte_boucle)
        pygame.display.flip()
        tab_robot = carte.tableau_robot()
        robot = False
        tab_action = []
        nb_tours_passes = 1
        if vent:
            print("VEEEEEEEENNNNNTTTT", vent)
            force = randint(1, 9)
            print(f"Force du vent: {force}/10 chance que le feu se propage")
            direction = choice(["N", "S", "E", "O"])
            print(direction)
        while continuer:
            compte_boucle += 1  # sert pour l'animation et la propagation des feux
            if vent:
                print("décompte avant propagation", 360 - compte_boucle)
                if compte_boucle >= 360:
                    carte.propagation_feu(force, direction)
                    compte_boucle = 0                                
            afficher_nature(fenetre, carte)
            afficher_feu(fenetre, carte, compte_boucle)
            afficher_robot(fenetre, carte, tab_robot)
            pygame.display.flip()
            for event in pygame.event.get():
                stop = False
                nb_feu = nombre_feu(carte.tableau_feu())
                if nb_feu == 0:
                    print("FELICITATIONS !!!")
                    afficher_nature(fenetre, carte)
                    afficher_robot(fenetre, carte, tab_robot)
                    pygame.display.flip()
                    sleep(5)
                    continuer = 0                        
                if event.type == MOUSEBUTTONDOWN :
                    position_clic = event.pos  # position du clic de la souris
                    x, y = coordonnee_case(position_clic, taille_case)  # coordonnée de la case où a eu lieu le clic
                    position = str((y,x))
                    case1 = tab_robot[y][x]
                    if case1[0] != 0:
                        robot = True
                        robot1 = case1[0]
                        print(f"Vous avez sélectionner le robot {robot1.nom}")
                    else :
                        robot = False
                        print("Il n'y a pas de robot sur cette case.")
                if event.type==KEYDOWN :
                    if robot:
                        if event.key==K_q:
                            tab_action = [robot1, position,'O']
                        elif event.key==K_d:
                            tab_action = [robot1, position,'E']
                        elif event.key==K_z:
                            tab_action = [robot1, position,'N']
                        elif event.key==K_s:
                            tab_action = [robot1, position,'S']
                        elif event.key==K_r:
                            tab_action = [robot1, position, 'Remplir']
                        elif event.key==K_v:
                            if robot1.nom[0] == "P":  # si c'est un robot à pattes
                                robot1.temps_vider(carte.tableau_feu())  # met à jour le nombre de tour nécessaire pour éteindre l'incendie
                            tab_action = [robot1, position, 'Vider']
                        else:
                            tab_action = []
                        if tab_action != []:  # permet de déclencher une action uniquement si une des touches que l'on souhaite a été appuyée
                            while not stop:
                                # lance une simulation et met les modifications dans les variables
                                tab_robot, tab_action, nb_tours_passes, stop = tour_par_tour(carte, tab_action, tab_robot, nb_tours_passes)
                                position = tab_action[1]  # met les nouveaux coordonnées
                                print(nb_tours_passes)
                                compte_boucle += 1                            
                                if compte_boucle >= 360:
                                    if vent:
                                        carte.propagation_feu(force, direction)
                                        compte_boucle = 0
                        
                    if event.key == K_ESCAPE :
                        continuer = 0
                    if event.key == K_SPACE:
                        pause_jeu(carte, fenetre)
                elif event.type == QUIT :
                    continuer = 0
            afficher_nature(fenetre, carte)
            afficher_feu(fenetre, carte, compte_boucle)
            afficher_robot(fenetre, carte, tab_robot)
            clock.tick(1)
            pygame.display.flip()
    except:
        traceback.print_exc()





