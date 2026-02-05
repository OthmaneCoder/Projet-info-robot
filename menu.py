import pygame
import sys
from pygame.locals import *
from class_simulation import *
from interface import *
from class_carte import *
from tour_par_tour import *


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

class Option:
    """
    Classe représentant une option dans le menu de l'interface pygame.

    Attributes:
        text (str): Texte de l'option.
        font (Font): Police de caractères pour le texte.
        rect (Rect): Rectangle délimitant la zone d'affichage de l'option.
        rendered_text (Surface): Texte rendu à partir de la police spécifiée.
        text_rect (Rect): Rectangle délimitant la zone d'affichage du texte rendu.
    """

    def __init__(self, text:str, font, rect):
        """
        Initialise une option avec le texte, la police et le rectangle spécifiés.

        Paramètres:
            text (str): Texte à afficher pour l'option.
            font (Font): Police de caractères pour le texte.
            rect (Rect): Rectangle délimitant la zone d'affichage de l'option.
        """
        self.text = text
        self.font = font
        self.rect = rect
        self.rendered_text = font.render(text, True, (255, 255, 255))
        self.text_rect = self.rendered_text.get_rect(center=rect.center)

    def dessiner(self, surface):
        """
        Dessine l'option sur la surface spécifiée.

        Paramètres:
            surface (Surface): Surface pygame sur laquelle dessiner l'option.
        """
        pygame.draw.rect(surface, (100, 100, 100), self.rect)
        surface.blit(self.rendered_text, self.text_rect)

class Menu:
    """
    Classe représentant un menu dans l'interface pygame.

    Attributes:
        title (str): Titre du menu.
        options (list): Liste des options du menu.
        font (Font): Police de caractères pour le texte du menu.
        background (Surface): Image de fond du menu.
        selectionne (int): Indice de l'option actuellement sélectionnée.
        sous_menu (Menu): Sous-menu actuellement affiché (None si aucun).
        menu_fin (Menu): Menu de fin actuellement affiché (None si aucun).
    """

    def __init__(self, title:str, options=None):
        """
        Initialise un menu avec le titre et les options spécifiées.

        Paramètres:
            title (str): Titre du menu.
            options (list, optionnel): Liste des options du menu. Par défaut, des options prédéfinies sont utilisées.
        """
        self.title = title
        self.font = pygame.font.Font(None, 45)
        self.background = pygame.image.load('images/fond_noir.png')
        self.options = options if options else [
            Option("Charger une simulation", self.font, pygame.Rect(165, 300, 420, 45)),
            Option("Rentrer les instructions", self.font, pygame.Rect(165, 400, 420, 45)),
            Option("Quitter", self.font, pygame.Rect(270, 580, 200, 40))]
        self.selectionne = 0
        self.menu_principal = None
        self.sous_menu = None  # contiendra un Menu
        self.menu_fin = None
        self.menu_vent = None # modif
        self.last_key = None
        self.vent = False
        pygame.display.set_caption(title)

    def dessiner(self, surface):
        """
        Dessine le menu sur la surface pygame spécifiée.

        Paramètres:
            surface (Surface): Surface pygame sur laquelle dessiner le menu.
        """
        self.background = pygame.transform.scale(self.background, surface.get_size())
        surface.blit(self.background, (0, 0))

        title_font = pygame.font.Font(None, 70)
        title_text = title_font.render(self.title, True, (255, 255, 255))
        title_rect = title_text.get_rect(center=(380, 85))
        surface.blit(title_text, title_rect)

        if self.sous_menu:
            self.sous_menu.dessiner(surface)
            self.blit_images(surface)
        elif self.menu_fin:
            self.menu_fin.dessiner(surface)
        else:
            pointer_x = self.options[self.selectionne].rect.left - 8
            pointer_y = self.options[self.selectionne].rect.centery

            for option in self.options:
                option.dessiner(surface)

            pointer_font = pygame.font.Font(None, 50)
            pointer_text = pointer_font.render("> ", True, (255, 255, 255))
            pointer_rect = pointer_text.get_rect(midright=(pointer_x, pointer_y))
            surface.blit(pointer_text, pointer_rect)

    def blit_images(self, surface):
        """
        Affiche les images de fond sur la surface pygame spécifiée.

        Paramètres:
            surface (Surface): Surface pygame sur laquelle afficher les images.
        """
        dimensions = (190, 150)
        try:
            image1 = pygame.image.load('images/fonds/carteSujet.png')
            image1 = pygame.transform.scale(image1, dimensions)
            surface.blit(image1, (105, 230))

            image2 = pygame.image.load('images/fonds/desertOfDeath.png')
            image2 = pygame.transform.scale(image2, dimensions)
            surface.blit(image2, (105, 450))

            image3 = pygame.image.load('images/fonds/mushroomOfHell.png')
            image3 = pygame.transform.scale(image3, dimensions)
            surface.blit(image3, (455, 230))

            image4 = pygame.image.load('images/fonds/spiralOfMadness.png')
            image4 = pygame.transform.scale(image4, dimensions)
            surface.blit(image4, (455, 450))

        except pygame.error as e:
            print(f"Erreur lors du chargement de l'image: {e}")

    def gestion_event(self, event):
        """
        Gère les événements pygame selon l'état actuel du menu.

        Paramètres:
            event (Event): Événement pygame à gérer.
        """
        if self.menu_fin:
            self.gestion_event_fin(event)
        elif self.menu_vent:
            self.gestion_event_menu_vent(event)
        elif self.sous_menu:
            self.gestion_event_sous_menu(event)
        else:
            self.gestion_event_menu(event)

    def gestion_event_menu(self, event):
        """
        Gère les événements pygame pour le menu principal.

        Paramètres:
            event (Event): Événement pygame à gérer.
        """
        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                pygame.quit()
                sys.exit()
            if event.key == K_UP:
                self.selectionne = (self.selectionne - 1) % len(self.options)
            elif event.key == K_DOWN:
                self.selectionne = (self.selectionne + 1) % len(self.options)
            elif event.key == K_RETURN:
                if self.selectionne == 0 or self.selectionne == 1:
                    self.sous_menu = Menu("Choisissez une carte", [
                        Option("Carte Sujet", self.font, pygame.Rect(50, 180, 300, 35)),
                        Option("Desert of Death", self.font, pygame.Rect(50, 400, 300, 35)),
                        Option("Mushroom of Hell", self.font, pygame.Rect(400, 180, 300, 35)),
                        Option("Spiral of Madness", self.font, pygame.Rect(400, 400, 300, 35)),
                        Option("Retour", self.font, pygame.Rect(270, 650, 180, 40))])
                elif self.selectionne == 2:
                    pygame.quit()
                    sys.exit()

    def gestion_event_sous_menu(self, event):
        """
        Gère les événements pygame pour le sous-menu.

        Paramètres:
            event (Event): Événement pygame à gérer.
        """
        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                self.sous_menu = None
            if event.key == K_UP:
                self.sous_menu.selectionne = (self.sous_menu.selectionne - 1) % len(self.sous_menu.options)
            elif event.key == K_DOWN:
                self.sous_menu.selectionne = (self.sous_menu.selectionne + 1) % len(self.sous_menu.options)
            elif event.key == K_RETURN:
                if self.sous_menu.selectionne == len(self.sous_menu.options) - 1:  # si le bouton retour est pressé
                    self.sous_menu = None
                    self.selectionne = 0
                elif self.selectionne == 1: # Si on a choisi le mode instruction
                    self.menu_vent = Menu("Un peu de difficulté ?", [
                        Option("Avec vent !", pygame.font.Font(None, 45), pygame.Rect(220, 275, 300, 35)),
                        Option("Sans vent...", pygame.font.Font(None, 45), pygame.Rect(220, 400, 300, 35)),
                        Option("Retour", pygame.font.Font(None, 45), pygame.Rect(220, 550, 300, 35)) ])
                else:
                    self.choix_carte()

    def gestion_event_menu_vent(self, event):
        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                self.menu_vent = None
            if event.key == K_UP:
                self.menu_vent.selectionne = (self.menu_vent.selectionne - 1) % len(self.menu_vent.options)
            elif event.key == K_DOWN:
                self.menu_vent.selectionne = (self.menu_vent.selectionne + 1) % len(self.menu_vent.options)
            elif event.key == K_RETURN:
                if self.menu_vent.selectionne == 0:
                    self.vent = True
                    self.choix_carte()
                elif self.menu_vent.selectionne == 1:
                    self.vent = False
                    self.choix_carte()
                elif self.menu_vent.selectionne == 2:
                    self.menu_vent = None
        
                        

    def gestion_event_fin(self, event):
        """
        Gère les événements pygame pour le menu de fin.

        Paramètres:
            event (Event): Événement pygame à gérer.
        """
        if event.type == KEYDOWN:
            if event.key != self.last_key:
                if event.key == K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if event.key == K_UP:
                    self.menu_fin.selectionne = (self.menu_fin.selectionne - 1) % len(self.menu_fin.options)
                elif event.key == K_DOWN:
                    self.menu_fin.selectionne = (self.menu_fin.selectionne + 1) % len(self.menu_fin.options)
                elif event.key == K_RETURN:
                    if self.menu_fin.selectionne == 0:
                        self.restart()
                    elif self.menu_fin.selectionne == 1:
                        pygame.quit()
                        sys.exit()
                self.last_key = event.key  # Met à jour la dernière touche pressée

        elif event.type == KEYUP:
            if event.key == self.last_key:
                self.last_key = None

    def choix_carte(self):
        """
        Traite la sélection d'une carte dans les menus.
        """
        if self.sous_menu.selectionne in [0, 1, 2, 3]:
            if self.selectionne == 0:
                self.choix_simu()
            elif self.selectionne == 1:
                self.choix_jeu()
        self.sous_menu = None
        self.menu_vent = None
        self.selectionne = 0

    def choix_simu(self):
        """
        Gère le choix d'une simulation à lancer.

        Renvoie:
            None
        """
        if self.sous_menu.selectionne == 0:
            self.lancer_simu("cartes/carteSujet.map", 'simulations/actions_carteSujet.csv')
        elif self.sous_menu.selectionne == 1:
            self.lancer_simu("cartes/desertOfDeath-20x20.map", 'simulations/actions_desert.csv')
        elif self.sous_menu.selectionne == 2:
            self.lancer_simu("cartes/mushroomOfHell-20x20.map", 'simulations/actions_mushroom.csv')
        elif self.sous_menu.selectionne == 3:
            self.lancer_simu("cartes/spiralOfMadness-50x50.map", 'simulations/actions_spiral.csv')

    def choix_jeu(self):
        """
        Gère le choix d'un jeu à lancer.
        """
        if self.sous_menu.selectionne == 0:
            self.lancer_jeu("cartes/carteSujet.map")
        elif self.sous_menu.selectionne == 1:
            self.lancer_jeu("cartes/desertOfDeath-20x20.map")
        elif self.sous_menu.selectionne == 2:
            self.lancer_jeu("cartes/mushroomOfHell-20x20.map")
        elif self.sous_menu.selectionne == 3:
            self.lancer_jeu("cartes/spiralOfMadness-50x50.map")

    def lancer_simu(self, carte, fichier:str):
        """
        Lance une simulation avec la carte et le fichier spécifiés.

        Paramètres:
            carte (str): Chemin vers le fichier de carte.

        Renvoie:
            None
        """
        pygame.font.init()
        Carte = creer_carte(carte)
        simulation = Simulation(Carte, fichier, self)
        pygame.display.set_caption("Simulation en cours")
        interface_fct(Carte, simulation)
        self.menu_fin = Menu("Fin du jeu",
                                          [Option("Restart", pygame.font.Font(None, 45), pygame.Rect(220, 275, 300, 35)),
                                          Option("Quitter", pygame.font.Font(None, 45), pygame.Rect(220, 550, 300, 35))])
        
    def lancer_jeu(self, carte):
        """
        Lance un jeu avec la carte, le fichier d'actions et l'instance de jeu spécifiés.

        Paramètres:
            carte (str): Chemin vers le fichier de carte.
            fichier (str): Chemin vers le fichier d'actions pour le jeu.
            
        Renvoie:
            None
        """
        vent = self.vent
        Carte = creer_carte(carte)
        pygame.display.set_caption("Jeu en cours")  # Définit le titre de la fin du jeu
        interface_fct_instructions(Carte, vent)
        self.menu_fin = Menu("Fin du jeu",
                                        [Option("Restart", pygame.font.Font(None, 45), pygame.Rect(220, 275, 300, 35)),
                                         Option("Quitter", pygame.font.Font(None, 45), pygame.Rect(220, 550, 300, 35))])

    def restart(self):
        """
        Redémarre le menu en réinitialisant les attributs et en lançant un nouveau menu.

        Paramètres:
            None

        Renvoie:
            None
        """
        pygame.display.quit()  # Ferme la fenêtre actuelle
        pygame.display.init()  # Réinitialise le display de pygame

        window = pygame.display.set_mode((750, 750))  # Recrée la fenêtre
        self.lancer_menu(window)
        
    def lancer_menu(self, window = pygame.display.set_mode((750, 750))):
        """
        Lance le menu principal du jeu.

        Paramètres:
            window (Surface): Surface pygame représentant la fenêtre du jeu.

        Renvoie:
            None
        """
        self.menu_fin = None  # Réinitialise le menu de fin
        self.sous_menu = None  # Réinitialise le sous-menu
        self.menu_vent = None
        self.menu_fin = None
        pygame.init()
        continuer = True
        while continuer:
            

            if self.menu_fin: # si le menu de fin existe
                self.menu_fin.dessiner(window)
            elif self.menu_vent: #modif
                self.menu_vent.dessiner(window)
            elif self.sous_menu: # si le sous-menu existe
                self.sous_menu.dessiner(window)
                self.sous_menu.blit_images(window)
            else:  # sinon affiche le menu principal
                self.dessiner(window)
            for event in pygame.event.get():
                if event.type == QUIT:
                    continuer = False
                    pygame.quit()
                    exit()

                self.gestion_event(event)

            pygame.display.update()
