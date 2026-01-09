import pygame
from os.path import join  # Pour charger le fichier audio
from sprites import Sprite, SpriteAnime
from player import Joueur
from groups import TousLesSprites
from settings import TAILLE_TUILE, LARGEUR_FENETRE, HAUTEUR_FENETRE, RAYON_VISION


class Niveau:
    def __init__(self, carte_tmx, images_niveau):
        # Surface d'affichage
        self.surface_affichage = pygame.display.get_surface()
        self.largeur_niveau = carte_tmx.width * TAILLE_TUILE
        self.bas_niveau = carte_tmx.height * TAILLE_TUILE
        self.finisseur_niveau_rect = None
        self.niveau_termine = False  # Signal pour indiquer si le joueur a terminé le niveau

        # Chargement de l'arrière-plan
        level_properties = carte_tmx.get_layer_by_name('Data')[0].properties
        tuile_fond = images_niveau['bg_tiles'][level_properties['bg']] if 'bg' in level_properties else None

        # Groupes de sprites
        self.tous_les_sprites = TousLesSprites(largeur=carte_tmx.width, hauteur=carte_tmx.height, tuile_fond=tuile_fond)
        self.sprites_collision = pygame.sprite.Group()
        self.sprites_pic = pygame.sprite.Group()

        # Initialisation des éléments du niveau
        self.initialiser(carte_tmx, images_niveau)

        # Ajout de la musique
        self.jouer_musique()

    def jouer_musique(self):
        pygame.mixer.music.load(join('audio', 'musique 1.mp3'))  # Chemin vers le fichier audio
        pygame.mixer.music.set_volume(0.5)  # Volume (entre 0.0 et 1.0)
        pygame.mixer.music.play(-1)  # Boucle infinie

    def initialiser(self, carte_tmx, images_niveau):
        # Chargement des tuiles de terrain
        for x, y, surf in carte_tmx.get_layer_by_name('Terrain').tiles():
            Sprite(
                (x * TAILLE_TUILE, y * TAILLE_TUILE),
                surf,
                (self.tous_les_sprites, self.sprites_collision)
            )

        # Chargement des objets depuis la carte
        for objet in carte_tmx.get_layer_by_name('Objects'):
            if objet.name == 'player':
                # Initialisation du joueur
                self.joueur = Joueur(
                    pos=(objet.x, objet.y),
                    groupes=self.tous_les_sprites,
                    sprites_collision=self.sprites_collision,
                    sprites_pic=self.sprites_pic,
                    images=images_niveau['player']
                )
            elif objet.name in ('barrel', 'crate', 'chain'):
                # Objets décoratifs avec collision
                Sprite(
                    (objet.x, objet.y),
                    objet.image,
                    (self.tous_les_sprites, self.sprites_collision)
                )
            elif objet.name in ('fake', 'banner'):
                Sprite(
                    (objet.x, objet.y),
                    objet.image,
                    (self.tous_les_sprites)
                )
            elif objet.name in ('monster', 'pic'):
                # Pics avec une hitbox ajustée
                pic = Sprite(
                    (objet.x, objet.y),
                    objet.image,
                    (self.tous_les_sprites, self.sprites_pic)
                )
                pic.rect = pygame.Rect(objet.x, objet.y, 64, 64)
                pic.rect.inflate_ip(-16, -16)  # Réduction de la taille de la hitbox
            elif objet.name == 'door':
                # Porte de fin de niveau
                Sprite(
                    (objet.x, objet.y),
                    objet.image,
                    (self.tous_les_sprites)
                )
                self.finisseur_niveau_rect = pygame.Rect(
                    (objet.x, objet.y), (objet.width, objet.height)
                )

        # Chargement des animations d'eau
        for objet in carte_tmx.get_layer_by_name('Water'):
            lignes = int(objet.height / TAILLE_TUILE)
            colonnes = int(objet.width / TAILLE_TUILE)
            for ligne in range(lignes):
                for colonne in range(colonnes):
                    x = objet.x + colonne * TAILLE_TUILE
                    y = objet.y + ligne * TAILLE_TUILE
                    if ligne == 0:
                        SpriteAnime((x, y), images_niveau['water_top'], self.tous_les_sprites)
                    else:
                        Sprite((x, y), images_niveau['water_body'], self.tous_les_sprites)

    def verifier_contraintes(self):
        # Empêcher le joueur de sortir des limites horizontales
        if self.joueur.rect_zone_contact.left <= 0:
            self.joueur.rect_zone_contact.left = 0
        if self.joueur.rect_zone_contact.right >= self.largeur_niveau:
            self.joueur.rect_zone_contact.right = self.largeur_niveau

        # Vérifie si le joueur tombe en bas du niveau
        if self.joueur.rect_zone_contact.bottom > self.bas_niveau:
            print('Le joueur est tombé en bas du niveau.')
            self.respawn_joueur()

        # Vérifie les collisions avec les pics
        for pic in self.sprites_pic:
            if self.joueur.rect_zone_contact.colliderect(pic.rect):
                print('Le joueur a touché un pic.')
                self.respawn_joueur()

        # Vérifie si le joueur atteint la fin du niveau
        if self.finisseur_niveau_rect and self.joueur.rect_zone_contact.colliderect(self.finisseur_niveau_rect):
            print('Succès : le joueur a terminé le niveau.')
            self.niveau_termine = True  # Marque le niveau comme terminé

    def respawn_joueur(self):
        if hasattr(self, 'joueur'):
            # Réinitialiser la position du joueur à son point de départ
            self.joueur.rect_zone_contact.topleft = (self.joueur.point_spawn.x, self.joueur.point_spawn.y)
            self.joueur.direction = pygame.math.Vector2(0, 0)
            print("Le joueur a été réinitialisé à son point de départ.")
        else:
            print("Erreur : joueur introuvable pour le respawn.")

    def appliquer_vision_reduite(self):
        joueur_x = self.joueur.rect_zone_contact.centerx + self.tous_les_sprites.decalage.x
        joueur_y = self.joueur.rect_zone_contact.centery + self.tous_les_sprites.decalage.y

        # Créer une surface pour l'effet
        mask_surface = pygame.Surface((LARGEUR_FENETRE *2, HAUTEUR_FENETRE*2), pygame.SRCALPHA)
        mask_surface.fill((0, 0, 0, 255))  # Remplir en noir opaque
        pygame.draw.circle(mask_surface, (0, 0, 0, 0), (int(joueur_x), int(joueur_y)), RAYON_VISION)
        self.surface_affichage.blit(mask_surface, (0, 0))

    def executer(self, dt: float):
        self.tous_les_sprites.update(dt)
        self.surface_affichage.fill('black')
        self.verifier_contraintes()
        self.tous_les_sprites.dessiner(self.joueur.rect_zone_contact.center)
        self.appliquer_vision_reduite()