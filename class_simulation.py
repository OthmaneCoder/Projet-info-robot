from time import sleep
from interface import *
import pygame

class Simulation:
    def __init__(self, carte, fichier: str, menu):
        """
        Initialise la simulation avec une carte et un fichier d'actions.

        Paramètres:
            carte (Carte): Instance de la classe Carte représentant la carte du jeu.
            fichier (str): Chemin vers le fichier CSV contenant les actions des robots.
            menu (Menu): Instance du menu pour gérer la simulation.
        """
        self.carte = carte
        self.carte_redemarrage = carte
        self.fichier = fichier
        self.temps_action = {}  # {id_robot : [<class_robot.Drone087634>, {1er ordre : nb_tours_pour_réaliser_action}]}
        self.menu = menu
        self.nb_tours_finis = 0

    def tableau_actions(self) -> list:
        """
        Lit les actions à partir d'un fichier CSV.

        Renvoie:
            list: Liste des actions des robots sous forme de listes.
        """
        actions = []
        f = open(self.fichier, 'r')
        lines = f.readlines()
        lines = lines[1:]
        for robot in lines:
            robot = robot[:-1].split(";")
            assert len(robot) == 3, f"Format incorrect pour la ligne d'action : {robot}"
            robot[2] = robot[2].split()  # scinde la chaîne de caractère d'actions en liste
            actions.append(robot)
            n_id = robot[0]
            self.temps_action[n_id] = -1  # initialise les clés du dictionnaire
        f.close()
        return actions

    def actions_en_dico(self, tab_robot:list, tab_actions:list, robot) -> dict:
        """
        Convertit les actions des robots en dictionnaire.

        Paramètres:
            tab_robot (list): Tableau contenant des [0] si pas de robots sur la case,
                              ou une liste de Robot, avec autant de robot qu'il y a sur la case.
            tab_actions (list): Tableau contenant la première action de chaque robot.

        Renvoie:
            dict: Un dictionnaire avec comme clé l'ID du robot, qui pointe vers une liste contenant en premier indice l'objet robot,
            et en deuxième indice un dictionnaire avec l'ordre qui pointe vers le nombre de tours à passer pour la réaliser.
        """
        directions = ["N", "S", "E", "O"]
        for action_robot in tab_actions:
            l = []
            n_id, position, directive = action_robot
            position = position[1:-1].split(',')  # enlève les parenthèses
            x, y = int(position[0]), int(position[1])
            robot.taille_case = self.carte.taille_case
            l.append(robot)
            dico = robot.dico_tour
            ordre = directive
            if ordre in directions:
                l.append({ordre : dico["deplacement"]})  # récupère le nombre de tours théoriques nécessaires
            elif ordre == "Vider" or ordre == "Remplir":  # pour réaliser l'ordre, calculé dans le fichier class_robot
                l.append({ordre : dico[ordre]})
            self.temps_action[n_id] = l
        return self.temps_action

    def simulate_next_step(self, tab_actions: list, tab_simulations: list, tab_robot: list) -> tuple:
        """
        Simule le prochain pas de temps en exécutant les actions des robots.

        Paramètres:
            tab_actions (list): Tableau 2D contenant la première action de chaque robot.
                                Sous la forme de : [['D1', '(3, 1)', 'O'], ['R1', '(5, 5)', 'N'], ['P1', '(4, 7)', 'S']]
            tab_simulations (list): Tableau des actions de toutes la simulation en cours.
            tab_robot (list): Tableau contenant des [0] si pas de robots sur la case,
                              ou une liste de Robot, avec autant de robot qu'il y a sur la case.

        Renvoie:
            tuple: Tableau des robots, tableau des actions, tableau des simulations, mis à jour après le pas de temps
            et un booléen indiquant si la simulation est terminée.
        """
        print("Début de la simulation du prochain pas de temps !!")
        continuer = True
        directions = ["N","S","E","O"]
        carte = self.carte
        tableau_feu = carte.tableau_feu()  # Stocke le tableau des incendies
        stop = 0  # nb robots qui ont fini
        for i in range(len(tab_actions)):  # pour chaque robot
            n_id, position, directive = tab_actions[i]
            pos1 = position
            position = position[1:-1].split(',')  # enlève les parenthèses
            x, y = int(position[0]), int(position[1])
            assert (0 <= x < len(tab_robot) and 0 <= y < len(tab_robot[0])), f"Position {position} en dehors de la carte."
            
            case1 = tab_robot[x][y] 
            for robot in case1:  # pour chaque robot sur la case (cas où les robots se croisent et ont la même position pendant un cours instant)
                assert robot, f"Le robot {n_id} n'a pas été trouvé en position {position}."
                if robot.nom[0] == n_id[0]:  # si la première lettre du nom est la même que celle de l'ID
                    robot.ID = n_id
                    robot.taille_case = self.carte.taille_case  # Important pour le calcul du temps des actions
                    if robot.taille_case >= 7000:  # augmente la vitesse des actions si la taille de la case est trop grande
                        robot.facteur = 60
                    robot.vitesse_terrain()  # met à jour la vitesse du robot en fonction de la nature de la case où il se trouve
                    # recalcule le nombre de tour nécessaire pour réaliser l'action en fonction de la nouvelle vitesse et du nouveau facteur
                    robot.dico_tour["deplacement"] = (int(robot.taille_case * 3.6))/ (int(robot.v_deplacement) * int(robot.facteur))
                    if robot.nom[0] == "P":  # si c'est un robot à pattes
                        robot.temps_vider(tableau_feu)  #met à jour le nombre de tour nécessaire pour éteindre l'incendie
                
                    # {id_robot : [<class_robot.Drone087634>, {1er ordre : nb_tours_pour_réaliser_action}]}
                    dico = self.actions_en_dico(tab_robot, tab_actions, robot)
                    if directive != []:  # Tant qu'il reste des actions
                        # si le nombre de tours passés est supérieur ou égal au nombre de tours nécessaires pour éxécuter l'action
                        if dico[robot.ID][1][directive] <= robot.tours_passes :  
                            print(f"{robot.ID} -- ordre:{directive} = {dico[robot.ID][1][directive]} tours")
                            if directive in directions:
                                robot.bouge(carte, directive, tab_robot)
                            if directive == 'Vider':
                                 robot.vider_robot(carte, tableau_feu)
                            elif directive == 'Remplir':
                                robot.remplir_robot(carte)
                            tab_simulations[i][2]= tab_simulations[i][2][1:]  # Passe à l'action suivante
                            robot.tours_passes = 1
                        else:
                            robot.tours_passes +=1  # Augmente le nombre de tours passés à attendre
                        print(f"Nombre de tours passés pour {robot.ID}:{robot.tours_passes}")
                        print(f"Nombre de tours restant pour exécuter l'ordre {directive} : {dico[robot.ID][1][directive]-robot.tours_passes}")
                    position = str((robot.case1.i, robot.case1.j))
                    tab_actions[i][1] = position  # Met à jour la position du robot pour le prochain pas de temps
                    print(f"ordre {directive} pour le robot {n_id} en position {position}")
                    if directive == []:  # Si un robot n'a plus d'ordre
                        stop +=1  # Le nombre de robot à l'arrêt augmente de 1
                print("Fin de la simulation du prochain pas de temps !!\n")
                if stop == len(tab_simulations) or len(carte.incendies) == 0:  # Si tous les robots sont à l'arrêt ou qu'il n'y a plus d'incendie
                    print("FELICITATIONS !!!")
                    self.nb_tours_finis += 1
                    if self.nb_tours_finis > 5:  # pour que la carte sans les feux puissent s'afficher
                        print('------------------- FIN DE LA SIMULATION !!!! -------------------------')
                        sleep(4)  # laisse affichée la map sans feu plus longtemps
                        continuer = False  # Arrête le jeu
        return tab_robot, tab_actions, tab_simulations, continuer  # Renvoie les tableaux mis à jour pour le prochain pas de temps





