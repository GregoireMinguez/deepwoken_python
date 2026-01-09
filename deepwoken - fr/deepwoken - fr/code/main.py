import pygame
from pytmx.util_pygame import load_pygame
from os.path import join
from settings import *
from level import Niveau
from support import *


# --------------------------------------------------------------[Initialise et exécute le jeu principal]--------------------------------------------------------------
class Jeu:
    def __init__(self):
        pygame.init()
        # Initialisation de la fenêtre d'affichage
        self.plein_ecran = False  # État du plein écran
        self.surface_affichage = pygame.display.set_mode((LARGEUR_FENETRE, HAUTEUR_FENETRE), pygame.RESIZABLE)
        pygame.display.set_caption('Deepwoken')
        self.horloge = pygame.time.Clock()
        self.importer_assets()

        # Charge les cartes TMX
        self.cartes_tmx = {
            0: load_pygame(join('data', 'levels', 'map 1.tmx')),  # Niveau 1 
            1: load_pygame(join('data', 'levels', 'map 2.tmx')),  # Niveau 2
            2: load_pygame(join('data', 'levels', 'map 3.tmx')),  # Niveau 3
            3: load_pygame(join('data', 'levels', 'map 4.tmx'))   # Niveau 4
        }
        # Index pour le niveau actuel
        self.niveau_actuel_index = 0  # Index pour le niveau actuel
        self.niveau_actuel = Niveau(self.cartes_tmx[self.niveau_actuel_index], self.images_niveau)

    # Mettre la fenetre en plein ecran
    def basculer_plein_ecran(self):
        self.plein_ecran = not self.plein_ecran
        if self.plein_ecran:
            self.surface_affichage = pygame.display.set_mode((LARGEUR_FENETRE, HAUTEUR_FENETRE), pygame.FULLSCREEN)
        else:
            self.surface_affichage = pygame.display.set_mode((LARGEUR_FENETRE, HAUTEUR_FENETRE), pygame.RESIZABLE)

    def changer_niveau(self):
        self.niveau_actuel_index += 1  
        # Incrémente l'index pour changer de niveau
        if self.niveau_actuel_index in self.cartes_tmx:
            print(f"Passage au niveau {self.niveau_actuel_index}")
            self.niveau_actuel = Niveau(self.cartes_tmx[self.niveau_actuel_index], self.images_niveau)
        elif self.niveau_actuel_index > 2:
            print("Félicitations ! Tous les niveaux sont terminés.")
            pygame.quit()
            sys.exit()

    # ------------------------------------------------------[Charge les ressources nécessaires au jeu]------------------------------------------------------
    def importer_assets(self):
        self.images_niveau = {
            'player': import_sub_folders('graphics', 'player'),
            'water_top': import_folder('graphics', 'level', 'water', 'top2'),
            'water_body': import_image('graphics', 'level', 'water', 'body2'),
            'bg_tiles': import_folder_dict('graphics', 'level', 'bg', 'tiles'),
        }

    # ------------------------------------------------------[Boucle principale du jeu]------------------------------------------------------
    def executer(self):
        while True:
            dt = self.horloge.tick(244) / 1000
            # Gère les événements
            for evenement in pygame.event.get():
                if evenement.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif evenement.type == pygame.KEYDOWN:
                    if evenement.key == pygame.K_F11:  # Touche F11 pour basculer en plein écran
                        self.basculer_plein_ecran()

            # Met à jour et dessine le niveau actuel
            self.niveau_actuel.executer(dt)
            
            # Vérifie si le niveau est terminé
            if self.niveau_actuel.niveau_termine:
                self.changer_niveau()

            pygame.display.update()

# Lancement du jeu
if __name__ == '__main__':
    jeu = Jeu()
    jeu.executer()