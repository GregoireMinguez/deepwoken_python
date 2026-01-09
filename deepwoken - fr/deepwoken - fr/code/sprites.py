import pygame
from settings import *

# --------------------------------------------------------------[Définit une classe pour les sprites de base]--------------------------------------------------------------
class Sprite(pygame.sprite.Sprite):
    def __init__(self, pos, surf=pygame.Surface((TAILLE_TUILE, TAILLE_TUILE)), groupes=None, name=None):
        super().__init__(groupes)
        self.image = surf
        self.rect = self.image.get_rect(topleft=pos)
        self.rect_precedent = self.rect.copy()
        self.name = name  # Ajout de l'attribut name

# --------------------------------------------------------------[Définit une classe pour les sprites animés]--------------------------------------------------------------
class SpriteAnime(Sprite):
    def __init__(self, pos, images, groupes, vitesse_animation=VITESSE_ANIMATION):
        self.images, self.index_image = images, 0
        super().__init__(pos, self.images[self.index_image], groupes)
        self.vitesse_animation = vitesse_animation

    # Anime le sprite
    def animer(self, dt):
        self.index_image += self.vitesse_animation * dt
        self.image = self.images[int(self.index_image % len(self.images))]

    # Met à jour le sprite animé
    def update(self, dt):
        self.animer(dt)