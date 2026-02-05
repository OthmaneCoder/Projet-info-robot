class Robot:
    def __init__(self, case1, v_deplacement:int, t_remplissage:int, capacite:int,
                 reservoir:int, v_intervention:int, facteur = 30, ID = ""):
        """
        Initialise un objet Robot avec les attributs spécifiés.

        Paramètres:
            case1 (Case): Case où se trouve actuellement le robot.
            v_deplacement (int): Vitesse de déplacement du robot en km/h.
            t_remplissage (int): temps de remplissage du réservoir du robot en minute.
            capacite (int): Capacité maximale du réservoir du robot en litres.
            reservoir (int): Quantité actuelle d'eau dans le réservoir du robot en litres.
            v_intervention (int): Vitesse d'intervention du robot en litres par seconde.
            facteur (int): Facteur d'accélération du temps pour le calcul des tours nécessaires. Par défaut 30.
        """
        self.case1 = case1
        self.v_deplacement = v_deplacement
        self.t_remplissage = t_remplissage
        self.capacite = capacite
        self.reservoir = reservoir
        self.v_intervention = v_intervention
        self.facteur = facteur
        self.ID = ID
        self.taille_case = 0
        self.dico_tour = {"deplacement" : (int(self.taille_case * 3.6))/ (int(self.v_deplacement) * int(self.facteur)),
                          "Remplir" : round((self.t_remplissage * 60) / self.facteur),
                          "Vider" : (int(self.capacite) / (int(self.v_intervention) * int(self.facteur)))}
        self.tours_passes = 0

    def deplacer(self, carte, direction:str, carte_robot:list):
        """
        Déplace le robot en changeant ses coordonnées dans le tableau des robots sur la carte.

        Paramètres:
            carte (Carte): Objet Carte sur laquelle se déplace le robot.
            direction (str): Direction dans laquelle le robot doit se déplacer ('N', 'E', 'S', 'O').
            carte_robot (list): Tableau des robots sur la carte.

        Renvoie:
            Case: Nouvelle case où se trouve le robot après déplacement.
        """
        assert direction in ['N', 'E', 'S', 'O'], "direction doit être 'N', 'E', 'S' ou 'O'"
        x, y = self.case1.i, self.case1.j  # coordonnées du présent
        case1 = carte_robot[x][y]
        future_case = carte.voisine((x, y), direction)
        x_f, y_f = future_case.i, future_case.j  # coordonnées du futur
        ind_robot = 0
        for i in range(len(case1)):  # pour chaque robot sur la case
            if case1[i] is self:
                ind_robot = i  # récupère l'indice du robot à déplacer dans la case
        if carte_robot[x_f][y_f][0] == 0:  # si sa case future est vide
            carte_robot[x_f][y_f][0] = case1.pop(ind_robot)  # remplace le 0 par le robot
        else:  # si il y a déjà un robot
            carte_robot[x_f][y_f].append(case1.pop(ind_robot))  # l'ajoute à la suite
        if case1 == []:  # si il n'y avait qu'un seul robot sur la case
            case1.append(0)  # remet un 0 sur la case
        self.case1 = future_case
        return self.case1

    def remplir(self, carte) -> int:
        """
        Remplit le réservoir du robot s'il est situé sur une case d'eau.

        Paramètres:
            carte (Carte): Objet Carte sur laquelle se déplace le robot.

        Renvoie:
            int: Quantité actuelle d'eau dans le réservoir après le remplissage.
        """
        if self.reservoir == -1 :
            print('Réservoir infini, pas besoin de remplir')
            return self.reservoir
        # Permet de vérifier si une case voisine est de l'eau
        position = self.case1.position
        N = carte.voisine(position, 'N')
        E = carte.voisine(position, 'E')
        S = carte.voisine(position, 'S')
        O = carte.voisine(position, 'O')
        coté = {'N' : carte.voisine(position, 'N'),
                'E' : carte.voisine(position, 'E'),
                'S' : carte.voisine(position, 'S'),
                'O' : carte.voisine(position, 'O')}
        plein = False
        for e in coté:  #pour chaque direction
            # Si carte.voisine(position, direction) ne renvoit pas "sortie de carte"
            # et que la case d'à côté est de l'eau et que le robot n'est pas plein
            if type(coté[e])!= str and coté[e].nature == 'EAU' and not plein:
                plein = True  # A trouvé une case d'eau : permet de ne pas se remplir deux fois
                if self.reservoir == self.capacite :
                    print("Réservoir déjà plein")
                else :
                    print("Remplissage possible")
                    self.reservoir = self.capacite
        if not plein:  # si après avoir regardé autour de lui, le robot n'est toujours pas plein
            print('Remplissage impossible, pas bien situé')
        print("quantité d'eau dans le réservoir :", self.reservoir)
        return self.reservoir
            
    def vider(self, carte, tableau_feu:list) -> int:
        """
        Vide le réservoir du robot en fonction de sa vitesse d'intervention.

        Paramètres:
            carte (Carte): Objet Carte sur laquelle se déplace le robot.
            tableau_feu (list): Tableau des incendies sur la carte.

        Reenvoie:
            int: Quantité actuelle d'eau dans le réservoir après la vidange.
        """
        if self.reservoir == 0:
            print('Réservoir vide')
        else :
            try :
                pos = self.case1.position
                incendie = tableau_feu[pos[0]][pos[1]]
                eau_necess = incendie.eau_necess
                # si il y a plus d'eau dans le réservoir que d'eau nécessaire pour éteindre l'incendie
                if self.reservoir >= eau_necess:  
                    eau_utilisee = eau_necess
                    self.reservoir = self.reservoir - eau_necess
                # si il y a moins d'eau dans le réservoir que d'eau nécessaire pour éteindre l'incendie
                elif self.reservoir < eau_necess:
                    eau_utilisee = self.reservoir
                    self.reservoir = 0
                incendie = incendie.eteindre(carte, eau_utilisee)
                tableau_feu[pos[0]][pos[1]] = incendie
                print("Eau necessaire pour finir d'éteindre le feu :", incendie.eau_necess)
            # si il n'y a pas d'incendie : 0.eteindre renvoie une AttributeError
            except AttributeError:  # permet de continuer le jeu
                print("Réservoir vidé mais il n'y avait pas d'incendie !")
                self.reservoir = 0
            print('Eau restante dans le réservoir :', self.reservoir)
        return self.reservoir
        
    
class Drone(Robot):                                                                
    def __init__(self, case1, v_deplacement = 100, t_remplissage = 30, capacite = 10000,
                 reservoir = 10000, v_intervention = 10000/30, facteur = 30, ID = ""):
        """
        Initialise un objet Drone avec les attributs spécifiés.

        Paramètres:
            case1 (Case): Case où se trouve actuellement le drone.
            v_deplacement (int): Vitesse de déplacement maximale du drone en cases par seconde. Par défaut 100.
            t_remplissage (int): temps de remplissage du réservoir du drone en minute. Par défaut 30.
            capacite (int): Capacité maximale du réservoir du drone en litres. Par défaut 10000.
            reservoir (int): Quantité actuelle d'eau dans le réservoir du drone en litres. Par défaut 10000.
            v_intervention (int): Vitesse d'intervention du drone en litres par seconde. Par défaut 10000/30.
            facteur (int): Facteur d'accélération du temps pour le calcul des tours nécessaires. Par défaut 30.
        """
        super().__init__(case1, v_deplacement, t_remplissage, capacite, reservoir, v_intervention, facteur, ID)
        self.nom = 'DRONE'
        self.accessible = ['ROCHE', 'EAU', 'HABITAT', 'FORET','TERRAIN_LIBRE']
        self.inaccessible = []
        self.nerf = []
        if self.v_deplacement > 150:  # vitesse maximale autorisée pour le Drone
            self.v_deplacement = 150
        self.taille_case = 0
        self.dico_tour = {"deplacement" : (int(10000 * 3.6))/ (int(self.v_deplacement) * int(self.facteur)),
                          "Remplir" : ((int(self.t_remplissage) * 60) / int(self.facteur)),
                          "Vider" : (int(self.capacite) / (int(self.v_intervention) * int(self.facteur)))}

    def vitesse_terrain(self) -> int:
        """
        Retourne la vitesse de déplacement maximale du drone.

        Renvoie:
            int: Vitesse de déplacement maximale du drone en cases par seconde.
        """
        return self.v_deplacement
    
    def bouge(self, carte, direction:str, carte_robot:list):
        """
        Déplace le drone dans la direction spécifiée sur la carte, en vérifiant la validité du terrain.

        Paramètres:
            carte (Carte): Objet Carte sur laquelle se déplace le drone.
            direction (str): Direction dans laquelle le drone doit se déplacer ('N', 'E', 'S', 'O').
            carte_robot (list): Tableau des robots sur la carte.

        Renvoie:
            Case: Nouvelle case où se trouve le drone après déplacement.
        """
        # Si le robot est sur une extrémité mais reçoit un ordre qui le ferait sortir de la carte
        # carte.voisine(self.case1.position, direction) renverrait "sortie de carte"
        # et "sortie de carte".nature une AttributeError
        try:  
            if carte.voisine(self.case1.position, direction).nature in self.inaccessible:
                print("endroit inaccessible")
                return self.case1
            else:
                super().deplacer(carte, direction, carte_robot)  # Appel la méthode de la super class Robot
        except AttributeError:
            print("Attention sortie de carte")

    def remplir_robot(self, carte) -> int:
        """
        Remplit le réservoir du drone s'il est situé sur une case d'eau.

        Paramètre:
            carte (Carte): Objet Carte sur laquelle se déplace le drone.

        Renvoie:
            int: Quantité actuelle d'eau dans le réservoir après le remplissage.
        """
        if self.reservoir <= self.capacite :
            if self.case1.nature == 'EAU':  # se remplit au dessus de la case EAU contrairement aux autres               
                if self.reservoir >= self.capacite:
                    self.reservoir = self.capacite
                    print("Réservoir plein")
                else :
                    self.reservoir = self.capacite
            else:
                print('Remplissage impossible, pas bien situé')
        else :
            self.reservoir = self.capacite
            print("Réservoir déjà plein")
        print("quantité d'eau dans le réservoir :", self.reservoir)
        return self.reservoir

    def vider_robot(self, carte, tableau_feu:list) -> int:
        """
        Vide le réservoir du drone en fonction de sa vitesse d'intervention.

        Paramètres:
            carte (Carte): Objet Carte sur laquelle se déplace le drone.
            tableau_feu (list): Tableau des incendies sur la carte.

        Renvoie:
            int: Quantité actuelle d'eau dans le réservoir après la vidange.
        """
        super().vider(carte, tableau_feu)  # Appel la méthode de la super class Robot


class Roues(Robot):
    def __init__(self, case1, v_deplacement = 80, t_remplissage = 10, capacite = 5000,
                 reservoir = 5000, v_intervention = 100/5, facteur = 30, ID = ""):
        """
        Initialise un objet Robot à roues avec les attributs spécifiés.

        Paramètres:
            case1 (Case): Case où se trouve actuellement le robot à roues.
            v_deplacement (int): Vitesse de déplacement maximale du robot à roues en cases par seconde. Par défaut 80.
            t_remplissage (int): temps de remplissage du réservoir du robot à roues en minute. Par défaut 10.
            capacite (int): Capacité maximale du réservoir du robot à roues en litres. Par défaut 5000.
            reservoir (int): Quantité actuelle d'eau dans le réservoir du robot à roues en litres. Par défaut 5000.
            v_intervention (float): Vitesse d'intervention du robot à roues en litres par seconde. Par défaut 100/5.
            facteur (int): Facteur d'accélération du temps pour le calcul des tours nécessaires. Par défaut 30.
        """
        super().__init__(case1, v_deplacement, t_remplissage, capacite, reservoir, v_intervention, facteur, ID)
        self.nom = 'ROUES'
        self.accessible = ['HABITAT', 'TERRAIN_LIBRE']
        self.inaccessible = ['EAU', 'ROCHE', 'FORET']
        self.nerf = []
        self.taille_case = 0
        self.dico_tour = {"deplacement" : (int(10000 * 3.6))/ (int(self.v_deplacement) * int(self.facteur)),
                          "Remplir" : ((int(self.t_remplissage) * 60) / int(self.facteur)),
                          "Vider" : (int(self.capacite) / (int(self.v_intervention) * int(self.facteur)))}
        
    def vitesse_terrain(self) -> int:
        """
        Retourne la vitesse de déplacement maximale du robot à roues.

        Renvoie:
            int: Vitesse de déplacement maximale du robot à roues en cases par seconde.
        """
        return self.v_deplacement
    
    def bouge(self, carte, direction:str, carte_robot:list):
        """
        Déplace le robot à roues dans la direction spécifiée sur la carte, en vérifiant la validité du terrain.

        Paramètres:
            carte (Carte): Objet Carte sur laquelle se déplace le robot à roues.
            direction (str): Direction dans laquelle le robot à roues doit se déplacer ('N', 'E', 'S', 'O').
            carte_robot (list): Tableau des robots sur la carte.

        Renvoie:
            Case: Nouvelle case où se trouve le robot à roues après déplacement.
        """
        try:  # Si ne peut pas accéder à la case voisine (car fait parti de sa caractéristique)
            if carte.voisine(self.case1.position, direction).nature in self.inaccessible:
                print("endroit inaccessible")
                return self.case1
            else:  # sinon si la case voisine fait partie du terrain accessible
                super().deplacer(carte, direction, carte_robot)  # Appel la méthode de la super class Robot
        except AttributeError:
            print("Attention sortie de carte")

    def remplir_robot(self, carte) -> int:
        """
        Remplit le réservoir du robot à roues s'il est situé sur une case d'eau.

        Paramètres:
            carte (Carte): Objet Carte sur laquelle se déplace le robot à roues.

        Renvoie:
            int: Quantité actuelle d'eau dans le réservoir après le remplissage.
        """
        super().remplir(carte)  # Appel la méthode de la super class Robot
        return self.reservoir
    
    def vider_robot(self, carte, tableau_feu:list) -> int:
        """
        Vide le réservoir du robot à roues en fonction de sa vitesse d'intervention.

        Paramètres:
            carte (Carte): Objet Carte sur laquelle se déplace le robot à roues.
            tableau_feu (list): Tableau des incendies sur la carte.

        Renvoie:
            int: Quantité actuelle d'eau dans le réservoir après la vidange.
        """
        super().vider(carte, tableau_feu)  # Appel la méthode de la super class Robot


class Chenilles(Robot):
    def __init__(self, case1, v_deplacement = 60, t_remplissage = 5, capacite = 2000,
                 reservoir = 2000, v_intervention = 100/8, facteur = 30, ID = ""):
        """
        Initialise un objet Robot à chenilles avec les paramètres spécifiés.

        Paramètres:
            case1 (Case): Case où se trouve actuellement le robot à chenilles.
            v_deplacement (int): Vitesse de déplacement maximale du robot à chenilles en cases par seconde. Par défaut 60.
            t_remplissage (int): temps de remplissage du réservoir du robot à chenilles en minute. Par défaut 5.
            capacite (int): Capacité maximale du réservoir du robot à chenilles en litres. Par défaut 2000.
            reservoir (int): Quantité actuelle d'eau dans le réservoir du robot à chenilles en litres. Par défaut 2000.
            v_intervention (float): Vitesse d'intervention du robot à chenilles en litres par seconde. Par défaut 100/8.
            facteur (int): Facteur d'accélération du temps pour le calcul des tours nécessaires. Par défaut 30.
        """
        super().__init__(case1, v_deplacement, t_remplissage, capacite, reservoir, v_intervention, facteur, ID)
        self.nom = 'CHENILLES'
        self.accessible = ['HABITAT', 'TERRAIN_LIBRE', 'FORET']
        self.inaccessible = ['EAU', 'ROCHE']
        self.nerf = ['FORET']
        self.v_deplacement_copie = v_deplacement
        if self.v_deplacement > 80:  # vitesse maximale autorisée pour le robot Chenilles
            self.v_deplacement = 80
        self.taille_case = 0
        self.dico_tour = {"deplacement" : (int(10000 * 3.6))/ (int(self.v_deplacement) * int(self.facteur)),
                          "Remplir" : ((int(self.t_remplissage) * 60) / int(self.facteur)),
                          "Vider" : (int(self.capacite) / (int(self.v_intervention) * int(self.facteur)))}
        
    def vitesse_terrain(self) -> int:
        """
        Renvoie la vitesse de déplacement maximale du robot à chenilles, ajustée si nécessaire en fonction du terrain.

        Renvoie:
            int: Vitesse de déplacement maximale du robot à chenilles en cases par seconde.
        """
        if self.case1.nature in self.nerf:  # Si le terrain sur lequel se trouve le robot est difficile (selon ses caractéristiques)
            self.v_deplacement_nerf = self.v_deplacement / 2  # Il voit sa vitesse nerfée
            return self.v_deplacement
        else:  # si le terrain précédent était difficile mais plus celui sur lequel se trouve le robot
            self.v_deplacement = self.v_deplacement_copie  # récupère sa vitesse de base
            return self.v_deplacement
    
    def bouge(self, carte, direction:str, carte_robot:list):
        """
        Déplace le robot à chenilles dans la direction spécifiée sur la carte, en vérifiant la validité du terrain.

        Paramètres:
            carte (Carte): Objet Carte sur laquelle se déplace le robot à chenilles.
            direction (str): Direction dans laquelle le robot à chenilles doit se déplacer ('N', 'E', 'S', 'O').
            carte_robot (list): Tableau des robots sur la carte.

        Renvoie:
            Case: Nouvelle case où se trouve le robot à chenilles après déplacement.
        """
        try:
            if carte.voisine(self.case1.position, direction).nature in self.inaccessible:
                print("endroit inaccessible")
                return self.case1
            else:
                super().deplacer(carte, direction, carte_robot) 
        except AttributeError:
            print('Attention sortie de carte')
                   
    def remplir_robot(self, carte) -> int:
        """
        Remplit le réservoir du robot à chenilles s'il est situé sur une case d'eau.

        Paramètres:
            carte (Carte): Objet Carte sur laquelle se déplace le robot à chenilles.

        Renvoie:
            int: Quantité actuelle d'eau dans le réservoir après le remplissage.
        """
        super().remplir(carte)
        return self.reservoir

    def vider_robot(self, carte, tableau_feu:list) -> int:
        """
        Vide le réservoir du robot à chenilles en fonction de sa vitesse d'intervention.

        Paramètres:
            carte (Carte): Objet Carte sur laquelle se déplace le robot à chenilles.
            tableau_feu (list): Tableau des incendies sur la carte.

        Renvoie:
            int: Quantité actuelle d'eau dans le réservoir après la vidange.
        """
        super().vider(carte, tableau_feu)


class Pattes(Robot):
    def __init__(self, case1, v_deplacement = 30, t_remplissage = -1, capacite = -1,
                 reservoir = -1, v_intervention = 10/1, facteur = 30, ID = ""):
        """
        Initialise un objet Robot à pattes avec les paramètres spécifiés.

        Paramètres:
            case1 (Case): Case où se trouve actuellement le robot à pattes.
            v_deplacement (int): Vitesse de déplacement maximale du robot à pattes en cases par seconde. Par défaut 30.
            t_remplissage (int): temps de remplissage du réservoir du robot à pattes en minute. Par défaut -1 car ne se remplit pas.
            capacite (int): Capacité maximale du réservoir du robot à pattes en litres. Par défaut -1 car a un réservoir infini.
            reservoir (int): Quantité actuelle d'eau dans le réservoir du robot à pattes en litres. Par défaut -1 car ne se vide pas.
            v_intervention (float): Vitesse d'intervention du robot à pattes en litres par seconde. Par défaut 10/1.
            facteur (int): Facteur d'accélération du temps pour le calcul des tours nécessaires. Par défaut 30.
        """
        super().__init__(case1, v_deplacement, t_remplissage, capacite, reservoir, v_intervention, facteur, ID)
        self.nom = 'PATTES'
        self.accessible = ['HABITAT', 'TERRAIN_LIBRE', 'FORET', 'ROCHE']
        self.inaccessible = ['EAU']
        self.nerf = ['ROCHE']
        self.v_deplacement_copie = v_deplacement
        self.taille_case = 0
        self.dico_tour = {"deplacement" : (int(10000 * 3.6))/ (int(self.v_deplacement) * int(self.facteur)),
                          "Remplir" : 0,
                          "Vider" : 0}

    def temps_vider(self, tableau_feu:list):
        pos = self.case1.position
        incendie = tableau_feu[pos[0]][pos[1]]
        if incendie:
            eau_necess = incendie.eau_necess
            self.dico_tour["Vider"] = eau_necess / (int(self.v_intervention) * int(self.facteur))
            print(f"Nombre de tour pour éteindre avec Patte: {self.dico_tour['Vider']}")
        
    def vitesse_terrain(self) -> int:
        """
        Renvoie la vitesse de déplacement maximale du robot à pattes, ajustée si nécessaire en fonction du terrain.

        Renvoie:
            int: Vitesse de déplacement maximale du robot à pattes en cases par seconde.
        """
        if self.case1.nature in self.nerf:
            self.v_deplacement = 10
            return self.v_deplacement
        else:
            self.v_deplacement = self.v_deplacement_copie
            return self.v_deplacement
    
    def bouge(self, carte, direction:str, carte_robot:list):
        """
        Déplace le robot à pattes dans la direction spécifiée sur la carte, en vérifiant la validité du terrain.

        Paramètres:
            carte (Carte): Objet Carte sur laquelle se déplace le robot à pattes.
            direction (str): Direction dans laquelle le robot à pattes doit se déplacer ('N', 'E', 'S', 'O').
            carte_robot (list): Tableau des robots sur la carte.

        Renvoie:
            Case: Nouvelle case où se trouve le robot à pattes après déplacement.
        """
        try: 
            if carte.voisine(self.case1.position, direction).nature in self.inaccessible:
                print("endroit inaccessible")
                return self.case1
            else:
                super().deplacer(carte, direction, carte_robot)
        except AttributeError:
             print("Attention sortie de carte")
        
    def remplir_robot(self, carte) -> str: 
        """
        Remplit le réservoir du robot à pattes.

        Paramètres:
            carte (Carte): Objet Carte sur laquelle se déplace le robot à pattes.

        Renvoie:
            str: Indication que le robot à pattes n'a pas besoin de se remplir ('n'a pas besoin de se remplir').
        """
        super().remplir(carte)
        return "n'a pas besoin de se remplir"

    def vider_robot(self, carte, tableau_feu:list):
        """
        Vide le réservoir du robot à pattes en intervenant sur les incendies à proximité.

        Paramètres:
            carte (Carte): Objet Carte sur laquelle se déplace le robot à pattes.
            tableau_feu (list): Tableau des incendies sur la carte.
        """
        try:
            pos = self.case1.position
            incendie = tableau_feu[pos[0]][pos[1]]
            eau_necess = incendie.eau_necess
            eau_utilisee = eau_necess
            incendie = incendie.eteindre(carte, eau_necess)
            tableau_feu[pos[0]][pos[1]] = incendie
            #print("\n \n \n", str(tableau_feu), "\n \n \n")
        except AttributeError:
            print("Pas d'incendie")
