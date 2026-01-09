import pygame
from pygame.math import Vector2 as vector
from settings import *

class Joueur(pygame.sprite.Sprite):
    def __init__(self, pos, groupes, sprites_collision, sprites_pic, images):
        super().__init__(groupes)

        # Images et animations
        self.images, self.index_image = images, 0
        self.etat, self.regarde_droite = 'idle', True
        self.image = self.images[self.etat][self.index_image]

        # Rectangles pour le joueur
        self.rect = self.image.get_frect(topleft=pos)
        self.rect_zone_contact = self.rect.inflate(-95, -73)
        self.rect_precedent = self.rect_zone_contact.copy()

        # Position de spawn (point de réapparition)
        self.point_spawn = vector(pos)

        # Attributs de mouvement
        self.direction = vector()
        self.vitesse = 200
        self.gravite = 1300
        self.saut = False
        self.hauteur_saut = 900

        # Groupes pour gérer les collisions
        self.sprites_collision = sprites_collision
        self.sprites_pic = sprites_pic
        self.en_contact = {'sol': False, 'gauche': False, 'droite': False}

    def gerer_entre(self):
        touches = pygame.key.get_pressed()
        vecteur_entree = vector(0, 0)
        if touches[pygame.K_d]:
            vecteur_entree.x += 1
            self.regarde_droite = True
        if touches[pygame.K_q]:
            vecteur_entree.x -= 1
            self.regarde_droite = False
        self.direction.x = vecteur_entree.normalize().x if vecteur_entree else vecteur_entree.x

        if touches[pygame.K_SPACE]:
            self.saut = True

    def deplacer(self, dt):
        # Sauvegarder la position avant de déplacer pour la gestion des collisions
        self.rect_zone_contact.x += self.direction.x * self.vitesse * dt
        self.verifier_collision_horizontal()

        # Appliquer la gravité et gérer la chute
        self.direction.y += self.gravite * dt
        self.rect_zone_contact.y += self.direction.y * dt
        self.verifier_collision_vertical()

        self.rect.center = self.rect_zone_contact.center

        # Gestion du saut
        if self.saut:
            if self.en_contact['sol']:
                self.direction.y = -self.hauteur_saut
            self.saut = False

    def verifier_collision_horizontal(self):
        """Vérifie les collisions horizontales"""
        for sprite in self.sprites_collision:
            if sprite.rect.colliderect(self.rect_zone_contact):
                if self.direction.x > 0:  # Collision à droite
                    self.rect_zone_contact.right = sprite.rect.left
                elif self.direction.x < 0:  # Collision à gauche
                    self.rect_zone_contact.left = sprite.rect.right

    def verifier_collision_vertical(self):
        """Vérifie les collisions verticales"""
        for sprite in self.sprites_collision:
            if sprite.rect.colliderect(self.rect_zone_contact):
                if self.direction.y > 0:  # Chute
                    self.rect_zone_contact.bottom = sprite.rect.top
                    self.direction.y = 0  # Arrêter la chute
                    self.en_contact['sol'] = True
                elif self.direction.y < 0:  # Saut
                    self.rect_zone_contact.top = sprite.rect.bottom
                    self.direction.y = 0  # Arrêter la montée

    def verifier_contact(self):
        rect_sol = pygame.Rect(self.rect_zone_contact.bottomleft, (self.rect_zone_contact.width, 2))
        rects_collision = [sprite.rect for sprite in self.sprites_collision]
        self.en_contact['sol'] = rect_sol.collidelist(rects_collision) != -1

    def obtenir_etat(self):
        if self.en_contact['sol']:
            if self.direction.x == 0:
                self.etat = 'idle'
            else:
                self.etat = 'run'
        else:
            if self.direction.y < 0:
                self.etat = 'jump'
            else:
                self.etat = 'fall'

    def animer(self, dt):
        self.index_image += VITESSE_ANIMATION * dt
        self.image = self.images[self.etat][int(self.index_image % len(self.images[self.etat]))]
        self.image = pygame.transform.flip(self.image, True, False) if not self.regarde_droite else self.image

    def reset_position(self):
        """Réinitialise la position du joueur à son point de spawn."""
        self.rect_zone_contact.topleft = self.point_spawn
        self.rect.center = self.rect_zone_contact.center
        self.direction = vector(0, 0)
        print("Le joueur est mort.")

    def update(self, dt):
        self.rect_precedent = self.rect_zone_contact.copy()
        self.gerer_entre()
        self.deplacer(dt)
        self.verifier_contact()
        self.obtenir_etat()
        self.animer(dt)