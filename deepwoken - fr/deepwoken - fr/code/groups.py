from settings import *
from sprites import Sprite

# --------------------------------------------------------------[Définit un groupe personnalisé pour gérer tous les sprites]--------------------------------------------------------------
class TousLesSprites(pygame.sprite.Group):
    def __init__(self, largeur, hauteur, tuile_fond = None, limite_haute = 0):
        super().__init__()
        # Initialise la surface d'affichage et les bordures de la caméra
        self.surface_affichage = pygame.display.get_surface()
        self.decalage = vector()
        self.largeur, self.hauteur = largeur * TAILLE_TUILE, hauteur * TAILLE_TUILE
        self.bordures = {
            'gauche': 0,
            'droite': -self.largeur + LARGEUR_FENETRE,
            'bas': -self.hauteur + HAUTEUR_FENETRE,
            'haut': limite_haute}

        if tuile_fond:
            # Remplit l'arrière-plan avec des tuiles
            for colonne in range(largeur):
                for ligne in range(-limite_haute, hauteur):
                    x, y = colonne * TAILLE_TUILE, ligne * TAILLE_TUILE
                    Sprite((x, y), tuile_fond, self)

    # ------------------------------------------------------[Applique des contraintes à la caméra]------------------------------------------------------
    def contrainte_camera(self):
        # Ajuste le décalage de la caméra pour respecter les bordures
        self.decalage.x = self.decalage.x if self.decalage.x < self.bordures['gauche'] else self.bordures['gauche']
        self.decalage.x = self.decalage.x if self.decalage.x > self.bordures['droite'] else self.bordures['droite']
        self.decalage.y = self.decalage.y if self.decalage.y > self.bordures['bas'] else self.bordures['bas']
        self.decalage.y = self.decalage.y if self.decalage.y < self.bordures['haut'] else self.bordures['haut']

    # ------------------------------------------------------[Dessine les sprites sur l'écran avec un décalage]------------------------------------------------------
    def dessiner(self, position_cible: tuple[float, float]):
        # Calcule le décalage pour centrer la caméra sur la position cible
        self.decalage.x = -(position_cible[0] - LARGEUR_FENETRE / 2)
        self.decalage.y = -(position_cible[1] - HAUTEUR_FENETRE / 2)
        self.contrainte_camera()

        # Parcourt tous les sprites et les dessine à leur position décalée
        for sprite in self:
            position_decalee = sprite.rect.topleft + self.decalage
            self.surface_affichage.blit(sprite.image, position_decalee)
