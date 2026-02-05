from class_incendie import *
from class_robot import *
from random import randint

class Case:
    def __init__(self, position: tuple, nature: str):
        """
        Initialise une case avec une position et une nature.

        Paramètres:
            position (tuple): Position de la case sous forme de coordonnées (i, j).
            nature (str): Nature de la case (roche, habitat, terrain, eau, forêt).

        Renvoie:
            None
        """
        self.i = position[0]
        self.j = position[1]
        self.position = position
        self.nature = nature
        
    def __str__(self) -> str:
        """
        Renvoie une représentation sous forme de chaîne de caractères de la case.

        Renvoie:
            str: Représentation de la case.
        """
        return f"position: {self.position}\nnature: {self.nature}"
        
class Carte:
    def __init__(self, n: int, m: int, taille_case: int, carte_text: list):
        """
        Initialise une carte avec des dimensions, une taille de case et un texte de configuration.

        Attributs:
            x (int): Nombre de lignes de la carte.
            y (int): Nombre de colonnes de la carte.
            taille_case (int): Taille de chaque case de la carte.
            carte_text (list): Liste de chaînes de caractères représentant la configuration de la carte.
            incendies (dict): Dictionnaire avec comme clés une position (tuple)
                              pointant vers l'incendie (Incendie) se trouvant à cet endroit
            incendies_eteints (bool): True si tous les incendies ont tous été éteints. False sinon

        Renvoie:
            None
        """
        self.x = n
        self.y = m
        self.taille_case = taille_case
        self.carte_text = carte_text
        self.incendies = {} # en clé la position en valeur l'incendie qui lui correspond
        self.incendies_eteints = False

    def tableau(self) -> list:
        """
        Renvoie un tableau contenant toutes les natures des cases du fichier carte_text.

        Renvoie:
            list: Tableau des natures des cases.
        """
        res = [[0 for j in range(self.y)] for i in range(self.x)]
        carte_text = self.carte_text[3:]
        for i in range(self.x):
            for j in range(self.y):
                cases = Case((i, j), carte_text[0][0])
                res[i][j] = cases.nature
                carte_text = carte_text[1:]
            carte_text = carte_text[1:]
        return res

    def trouver_Case(self, position:tuple, carte = False, feu = False, robot = False) -> list:
        """
        Renvoie la case en fonction des coordonnées, se trouvant sur le tableau carte, feu ou robot.

        Paramètres:
            position (tuple): Position de la case sous forme de coordonnées (i, j).
            carte (bool): Si True, cherche dans le tableau des cases.
            feu (bool): Si True, cherche dans le tableau des incendies.
            robot (bool): Si True, cherche dans le tableau des robots.

        Renvoie:
            list: La case trouvée.
        """
        if carte:
            tab = self.tableau()
            return Case((position[0], position[1]), tab[position[0]][position[1]])
        elif feu:
            tab = self.tableau_feu()
            return tab[position[0]][position[1]]
        elif robot:
            tab = self.tableau_robot()
            return tab[position[0]][position[1]]

    def voisine(self, position:tuple, direction:str):
        """
        Permet d'accéder à la case voisine en fonction de la direction donnée.

        Paramètres:
            position (tuple): Position de la case sous forme de coordonnées (i, j).
            direction (str): Direction pour trouver la case voisine dans ('N', 'S', 'E', 'O').

        Renvoie:
            Case: La case voisine.
        """
        pos_abs = position[0]
        pos_ord = position[1]
        tableau = self.tableau()
        
        if direction == 'N' and pos_abs > 0:
            return Case((pos_abs - 1, pos_ord), tableau[pos_abs-1][pos_ord])
        elif direction == 'S' and pos_abs < self.x - 1:
            return Case((pos_abs + 1, pos_ord), tableau[pos_abs+1][pos_ord])
        elif direction == 'E' and pos_ord < self.y - 1:
            return Case((pos_abs, pos_ord + 1), tableau[pos_abs][pos_ord+1])
        elif direction == 'O' and pos_ord > 0:
            return Case((pos_abs, pos_ord - 1), tableau[pos_abs][pos_ord-1])
        else:
            return 'sortie de carte'

    def tableau_feu(self) -> list:
        """
        Retourne un tableau de même dimension que la carte,
        0 correspond à une absence d'incendie sur la case, sinon il y en a une.

        Renvoie:
            list: Tableau des incendies.
        """
        if self.incendies_eteints:
            res2 = [[0 for i in range(self.x)] for j in range(self.y)]
        elif not self.incendies:  # Vérifie si le dictionnaire est vide
            res = []
            carte_text = self.carte_text
            for i in range(len(carte_text)):
                for j in range(len(carte_text[i])):
                    if carte_text[i][j] == '# Incendies':
                        res.append(carte_text[i:][j:])
            res = res[0]
            res2 = [[0 for i in range(self.x)] for j in range(self.y)]
            for i in range(len(res)):
                res[i] = res[i][0]
            nb_incendies = int(res[1])
            tab_feu = res[2:nb_incendies+2]
            for i in range(len(tab_feu)):
                tab_feu[i] = tab_feu[i].split()
                position = (int(tab_feu[i][0]), int(tab_feu[i][1]))
                nature_case = self.tableau()[position[0]][position[1]]
                if position not in self.incendies:
                    self.incendies[position] = Incendie(self, position, int(tab_feu[i][2]))
                res2[position[0]][position[1]] = self.incendies[position]
        else:  # Si des incendies ont déjà été créés, renvoie leurs instances
            res2 = [[0 for i in range(self.x)] for j in range(self.y)]
            for position, incendie in self.incendies.items():
                res2[position[0]][position[1]] = incendie
        return res2

    def tableau_robot(self) -> list:
        """
        Retourne un tableau de même dimension que la carte,
        0 correspond à une absence de robot sur la case, sinon il y en a un.

        Renvoie:
            list: Tableau des robots.
        """
        res = []
        carte_text = self.carte_text
        for i in range(len(carte_text)):
            for j in range(len(carte_text[i])):
                if carte_text[i][j] == '# Robots':
                    res += carte_text[i:][j:] # Extraction des lignes correspondant aux robots
        # res sous la forme de [['# Robots'], ['4'], ['7 8 ROUES'], ['7 9 DRONE'], ['7 10 PATTES'], ['7 11 CHENILLES']]
        for i in range(len(res)):
            res[i] = res[i][0]
        # res sous la forme de ['# Robots', '4', '7 8 ROUES', '7 9 DRONE', '7 10 PATTES', '7 11 CHENILLES']
        nb_robots = int(res[1])
        tab_robots = res[2:nb_robots+2]
        # tab_robots sous la forme de ['7 8 ROUES', '7 9 DRONE', '7 10 PATTES', '7 11 CHENILLES']
        res2 = [[[0] for j in range(self.y)] for i in range(self.x)] # crée une carte vierge
        for i in range(len(tab_robots)):
            tab_robots[i] = tab_robots[i].split()
            position = (int(tab_robots[i][0]),int(tab_robots[i][1]))
            nature_case = self.tableau()[position[0]][position[1]]
            case1 = res2[position[0]][position[1]]
            if tab_robots[i][2] == 'DRONE':
                case1[0] = Drone(Case(position,nature_case))
            elif tab_robots[i][2] == 'ROUES':
                case1[0] = Roues(Case(position,nature_case))
            elif tab_robots[i][2] == 'CHENILLES':
                case1[0] = Chenilles(Case(position,nature_case))
            elif tab_robots[i][2] == 'PATTES':
                case1[0] = Pattes(Case(position,nature_case))
        return res2

    def propagation(self, incendie, force, direction):
        try:
            pos = incendie.position
            case_voisine = self.voisine(pos, direction)
            nature = case_voisine.nature
            tab_proba = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
            value = randint(1,10)
            if nature == "ROCHE":
                force //= 2
            if value in tab_proba[0 : force - 1] and nature != "EAU":
                x, y = case_voisine.i, case_voisine.j
                position = (x, y)
                if position not in self.incendies:
                    self.incendies[position] = Incendie(self, (x, y), incendie.eau_necess / 1.5)
        except AttributeError:
            print(f"Le feu en position {pos} ne peut pas se propager dans cette direction... Tu as de la chance !")

    def propagation_feu(self, force, direction):
        dico_incendies = self.incendies.copy()
        for position in dico_incendies:
            self.propagation(dico_incendies[position], force, direction)
            


if __name__ == "__main__":
    #ne s'exécute que lorsque le fichier est exécuter en tant que script, 
    #mais pas lorsqu'il est importé en tant que module
    
    fichier = 'cartes/mushroomOfHell-20x20.map'

    def creer_carte(fichier):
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

    
    case = Case((0,0),'TERRAIN_LIBRE')
    carte = creer_carte(fichier)
    #print(carte.tableau_robot())
    #print("voisine:", carte.voisine((0, 1), "O"))
