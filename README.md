# Présentation de notre Projet

## Vue d'ensemble

Notre projet consiste en la création d'un jeu 2D modélisant l'extinction d'un feu sur une carte. Le joueur peut contrôler différents types de robots (présentant des propriétés différentes) en les déplacant au sein de la carte pour éteindre l'incendie.

### ➡️ Pré-requis et Installation:

- ✅ 1) 
Pour mener ce projet, il nous a fallu installer et utiliser plusieurs modules.

**Pygame** et **Tkinter**: Ces modules offrent des outils permettant de créer des jeux simples en 2D. Ces modules sont subdivisés en plusieurs sous-modules, permettant de seulement appeler les modules utiles.

Installation des module pygame et tkinter :
```
pip install pygame
pip install tkinter
```
Sur Windows et macOS, utilisez cette commande pour installer tkinter:

```
pip install tk
```

- ✅ 2) 
Le module **_traceback_**:
### À quoi sert le module `traceback` ?

Le module `traceback` est essentiel pour le débogage en Python et est en général déjà installé au préalable. Voici quelques-unes de ses utilisations principales :

- **Extraction de la trace de pile** : Vous pouvez extraire la trace de pile actuelle ou récente, ce qui est utile pour comprendre le contexte d'une exception.
- **Formatage de la trace de pile** : Le module permet de formater la trace de pile pour une sortie plus lisible.
- **Impression de la trace de pile** : Vous pouvez imprimer directement la trace de pile à l'écran ou dans un fichier, facilitant ainsi l'analyse des erreurs.

### ➡️ Class créées:

- 1)   La class **Carte** 🗺️ : Cette class permet de créer et par la suite d'afficher une carte composée de plusieurs cases. Elle est caractérisée par *la taille des cases* qui la composent, *leur nombre*, et un *tableau comportant la nature* de chacune des cases.


- 2)   La class **Case** ◾ : La class Case permet de créer un objet case que l'on utilisera par la suite afin de créer notre carte. Elle est définie par *sa position* au sein de la carte ainsi que sa *nature* (à savoir: *Terrain_libre, Eau, Foret, Habitat ou Roche*)


- 3)   La class **Incendie** 🧯 : La class Incendie créé un objet Incendie permettant par la suite de modéliser un feu défini sur un nombre précis de cases sur la carte. L'objet créé est caractérisé par *sa position* au sein de la carte ainsi que *la quantité d'eau nécessaire* à son extinction.


- 4)   La class **Robot** 🤖 : La class Robot permet de créer un objet robot caractérisé par *la case où il se situe*, *sa vitesse de déplacement*, *sa vitesse de remplissage en eau*, *sa capacité totale en eau*, *son réservoir* soit l'eau que le robot contient, *sa vitesse d'intervention*, *un facteur* permettant de réaliser les actions plus rapidement et un *identifiant unique* permettant de distinguer les robots entre eux. Il existe quatre sous class de robot, correspondant aux différents types de robot:
        * La class **Drone**
        * La class **Roue** 
        * La class **Patte**  
        * La class **Chenille**  


- 5)   Les class **Menu** et **Options** : La class Menu permet de créer un objet menu que l'on pourra ensuite afficher au lancement du jeu en tant que menu principal. Cette classe permet également de créer des sous-menus nécessaires au lancement du jeu. La class Options permet de créer des instances options qui seront affichés sur les différents menus pour constituer l'ensemble des options possibles pouvant etre choisies par l'utilisateur.


- 6)   La class **Simulation** : La class simulation permet de créer un objet simulation que l'on pourra par la suite lancer dans le jeu. A l'aide de fonctions auxiliaires, si l'utilisateur souhaite lancer une simulation, l'objet de cette class sera utilisé pour modéliser la simulation complète d'un scénario. 

### ➡️ Utilisation:

- 1   Lancer le programme présent dans le main qui s'occupera de démarrer tout le jeu et d'afficher premièrement le menu. Suivez ensuite les instructions du menu pour lancer le mode jeu ou bien le mode simulation à l'aide des flèches du haut et du bas. De meme, choisissez la carte que vous souhaitez. 
Une fois le mode "rentrer les instructions" lancée et la carte choisie, le joueur a la main sur ses robots. Pour sélectionner un robot, il suffit de cliquer sur la case ou il se trouve. Il est conseillé de ne pas donner les instructions trop rapidement.

- 2   Pour les scénarios, les fichiers permettant de lancer les simulations sont déja créés et l'utilisateur n'a aucunement besoin de rentrer de fichiers. Cependant, si l'utilisateur ne peut utiliser excel sur son appareil, il peut ouvrir ces fichiers d'actions dans le bloc-notes pour pouvoir tout de meme voir les actions.
Une fois une des simulations lancées, l'utilisateur a seulement besoin d'appuyer sur la touche espace pour simuler les différentes étapes de la simulation et ainsi la faire fonctionner.

Voici la liste des touches à connaitre pour jouer :

1)  Les déplacements : 
Q : aller à gauche | S : aller en bas | D : aller à droite | Z : aller en haut

2)  Les actions :
V : vider | R : Remplir 

3) Choix des options :
flèche du haut/bas pour déplacer le pointeur; entrée pour sélectionner l'option

4) Autre :
La touche Echap pour quitter le jeu ou la simulation avant sa fin (fonctionne comme la croix)


## Utilisation de GIT

Afin de réaliser ce projet, il nous a été indispensable de bien gérer nos dossiers et etre organisé. Pour cela, nous avons partagé nos dossiers en commun sur Gitlab et avons du utiliser des commandes facilitant le partage de nos codes et informations: Voici quelques commandes basiques de Git:
```
git clone
git status
git pull 
git add
git commit
git push
```
Pour mieux comprendre comment utiliser git, veuillez consulter ce [site](https://www.hostinger.fr/tutoriels/commandes-git) présentant les commandes indispensables pour le maitriser.
