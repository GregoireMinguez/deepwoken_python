import pygame, sys
from pygame.math import Vector2 as vector

# --------------------------------------------------------------[Définitions des paramètres globaux]--------------------------------------------------------------
# Dimensions de la fenêtre de jeu
LARGEUR_FENETRE, HAUTEUR_FENETRE = 1280, 720

# Taille d'une tuile (pour le placement des objets)
TAILLE_TUILE = 64

# Vitesse des animations (nombre de frames par seconde)
VITESSE_ANIMATION = 6

# Vision réduite du joueur (rayon dans lequel il peut voir)
RAYON_VISION = 200

# Limite à laquelle le joueur peut tomber
LIMITE_BAS = 1000
