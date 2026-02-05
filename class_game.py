import pygame
import sys
from pygame.locals import *

def tour_par_tour(carte, tab_action:list, tab_robot:list, cpt:int) -> tuple:
    """
    Effectue un tour de jeu pour un robot en fonction des actions spécifiées.

    Paramètres :
    - carte (Carte) : Instance de la classe Carte contenant les informations de la carte du jeu.
    - tab_action (list) : Liste contenant les actions à exécuter pour le robot, sous forme [robot, position, directives].
    - tab_robot (list) : Liste représentant l'état actuel de tous les robots sur la carte.
    - cpt (int) : Compteur du nombre de tours effectués.

    Retourne :
    - tuple : Tuple contenant les mises à jour de tab_robot, tab_action, cpt, et un booléen indiquant si l'action a été stoppée.
    """
    print(cpt)
    directions = ["N", "S", "O", "E"]
    tableau_feu = carte.tableau_feu()  # Stocker le tableau des incendies
    robot, position, directives = tab_action
    position = position[1:-1].split(',')  # enlève les parenthèses
    x, y = int(position[0]), int(position[1])
    assert 0 <= x < len(tab_robot) and 0 <= y < len(tab_robot[0]), f"Position {position} est en dehors de la carte"
    robot.vitesse_terrain()
    robot.taille_case = carte.taille_case
    robot.dico_tour["deplacement"] = (int(robot.taille_case * 3.6))/ (int(robot.v_deplacement) * int(robot.facteur))
    dico = robot.dico_tour
    stop = False
    assert robot, f"Robot n'est pas trouvé en position {position}."
    if robot.dico_tour['deplacement'] <= cpt:
        if directives in directions:
            robot.bouge(carte, directives, tab_robot)
            cpt = 1
            stop = True
        else:
            cpt += 1
    if directives == 'Vider':
        if robot.dico_tour['Vider'] <= cpt :
            robot.vider_robot(carte, tableau_feu)  # Passer le tableau des incendies en paramètre
            cpt = 1
            stop = True
    elif directives == 'Remplir' :
        if robot.dico_tour['Remplir'] <= cpt:
            robot.remplir_robot(carte)
            #print(robot.dico_tour['Remplir']) 
            cpt = 1
            stop = True
    else :
        cpt +=1
    position = str((robot.case1.i, robot.case1.j))
    tab_action[1] = position
    if stop :
        print(f"ordre {directives} for robot at position {position}")
    return tab_robot, tab_action, cpt, stop   
               
def coordonnee_case(position_clic:tuple, taille_case:int) -> tuple:
    """
    Convertit les coordonnées de clic de la souris en indices de case sur la carte.

    Paramètres :
    - position_clic (tuple) : Tuple contenant les coordonnées (x, y) du clic de la souris.
    - taille_case (int) : Taille en pixels d'une case sur la carte.

    Retourne :
    - tuple : Tuple contenant les indices (x, y) de la case correspondant au clic de la souris.
    """
    (x,y) = position_clic
    x = x//taille_case
    y = y//taille_case
    return x, y

def est_fini():
    tab_feu = carte.tableau_feu()
    for ligne in tab_feu:
        if ligne != 0:
            return False
    return True
