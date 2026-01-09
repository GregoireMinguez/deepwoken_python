import pygame
import sys
from os.path import join
from main import Jeu
from settings import *

pygame.init()

# Initialisation de Pygame
pygame.init()

# Dimensions initiales de la fenêtre
monitore_size = [pygame.display.Info().current_w, pygame.display.Info().current_h]
screen = pygame.display.set_mode((LARGEUR_FENETRE, HAUTEUR_FENETRE), pygame.RESIZABLE)
pygame.display.set_caption("Écran Titre du Jeu")

# Couleurs
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
OVERLAY_COLOR = (0, 0, 0, 180)  # Couleur semi-transparente pour l'effet flou
SLIDER_COLOR = (0, 255, 0)  # Couleur du curseur de volume
SLIDER_BG_COLOR = (50, 50, 50)  # Couleur du fond du slider

# Charger l'image de fond
background_image = pygame.image.load(join('graphics','Image', 'Ecran titre', 'ecran.png'))
background_image = pygame.transform.scale(background_image, (LARGEUR_FENETRE, HAUTEUR_FENETRE))

# Charger les images des caractères
char_images = {chr(i): pygame.image.load(join('graphics','Police', 'lettre', f'lettre_{chr(i)}.png')) for i in range(65, 91)}
char_images[' '] = pygame.Surface((50, 0))  # Image pour l'espace

# Charger l'image de la police (par exemple, une image qui correspond à un caractère ou à un logo)
font_image = pygame.image.load(join('graphics','Police','sbl','sbl_deuxpoint.png'))
font_image = pygame.transform.scale(font_image, (40, 40))  # Redimensionner l'image si nécessaire

# Texte à afficher
title_text = "DEEP"
subtitle_text = "WOKEN"
scale_factor_title = 2
scale_factor_subtitle = 1.5
scale_factor_text = 1
scale_factor_subtext = 0.5

# Gestion de l'effet flou
def apply_blur(surface, intensity=2):
    small_surface = pygame.transform.smoothscale(surface, (surface.get_width() // intensity, surface.get_height() // intensity))
    return pygame.transform.smoothscale(small_surface, surface.get_size())

# Fonction pour dessiner des rectangles avec des coins arrondis
def draw_rounded_rect(surface, color, rect, border_radius=20):
    pygame.draw.rect(surface, color, rect, border_radius=border_radius)

# Générer les surfaces pour le texte
def create_text_surfaces(text, scale_factor, x_start, y_start, spacing=-50):
    surfaces, rects = [], []
    x_offset = x_start
    for char in text:
        surface = char_images[char]
        scaled_surface = pygame.transform.scale(surface, (surface.get_width() * scale_factor, surface.get_height() * scale_factor))
        rect = scaled_surface.get_rect(topleft=(x_offset, y_start))
        surfaces.append(scaled_surface)
        rects.append(rect)
        x_offset += rect.width + spacing
    return surfaces, rects

title_surfaces, title_rects = create_text_surfaces(title_text, scale_factor_title, 10, 20)
subtitle_surfaces, subtitle_rects = create_text_surfaces(subtitle_text, scale_factor_title, 15, 120)

# Configuration des boutons
buttons = {
    "PLAY": (10, 300),
    "SETTINGS": (10, 400),
    "CREDITS": (10, 500),
}
button_surfaces = {}
button_rects = {}

for button_text, (x, y) in buttons.items():
    surfaces, rects = create_text_surfaces(button_text, scale_factor_subtitle, x, y, spacing=-50)
    button_surfaces[button_text] = surfaces
    button_rects[button_text] = rects

# Bouton "Return" pour les écrans secondaires (positionné en bas à gauche)
return_button_surfaces, return_button_rects = create_text_surfaces("RETURN", scale_factor_subtitle, 10, HAUTEUR_FENETRE - 100, spacing=-50)

# Texte et position des crédits
credits_text = [
    "Merci à tous ceux qui ont contribué !",
    "",
    "Codeur : Emenzo Harami",
    "",
    "Sound design : Gregoire Minguez",
    "",
    "Creation du personnage : Gregoire Minguez",
    "",
    "Graphiste : Raphael Pretelli",
    "",
    "Createur de map : Emenzo Harami et Raphael Pretelli",
    "",
    "Beta testeut : Damien Balme, Baptiste Cizeron, Diego Bonet",
    "",
    "MERCI À TOUS POUR VOTRE CONTRIBUTION AU PROJET"
]
credits_font = pygame.font.SysFont(None, 48)

# Initialisation du défilement des crédits
credit_positions = [HAUTEUR_FENETRE + i * 40 for i in range(len(credits_text))]  # Position initiale des crédits
credits_scroll_speed = 1  # Vitesse de défilement

# État de l'application
default_screen = True
show_settings = False
show_credits = False
running = True
fullscreen = False

# Gestion du son
sound_volume = 0.5
pygame.mixer.music.load(join('audio','musique titre.mp3')) # Remplacez par le chemin de votre fichier audio
pygame.mixer.music.set_volume(sound_volume)
pygame.mixer.music.play(-1)  # Lecture en boucle

# Variables pour le slider de volume
slider_rect = pygame.Rect(400, 250, 200, 10)  # Position et taille du slider
slider_handle_rect = pygame.Rect(400 + int(slider_rect.width * sound_volume), 250, 10, 10)  # Position du curseur
slider_dragging = False  # Flag pour savoir si le curseur est en train d'être déplacé

# Touches par défaut
default_controls = {
    "D": "Aller à droite",
    "Q": "Aller à gauche",
    "ESPACE": "Sauter"
}

# Boucle principale
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            if default_screen:
                for button_text, rects in button_rects.items():
                    if any(rect.collidepoint(mouse_pos) for rect in rects):
                        if button_text == "PLAY":
                            # Lancer le fichier main.py
                            jeu = Jeu()
                            jeu.executer()
                            
                            running = False
                            pygame.quit()  # Ferme la fenêtre de l'écran titre
                            sys.exit() 
                        elif button_text == "SETTINGS":
                            default_screen = False
                            show_settings = True
                        elif button_text == "CREDITS":
                            # Réinitialiser la position des crédits
                            credit_positions = [HAUTEUR_FENETRE + i * 40 for i in range(len(credits_text))]
                            default_screen = False
                            show_credits = True
            elif show_settings or show_credits:
                if any(rect.collidepoint(mouse_pos) for rect in return_button_rects):
                    default_screen = True
                    show_settings = False
                    show_credits = False

                # Vérifier si l'utilisateur interagit avec le slider
                if slider_rect.collidepoint(mouse_pos):
                    slider_dragging = True
                    sound_volume = (mouse_pos[0] - slider_rect.x) / slider_rect.width  # Calculer la position relative du curseur
                    sound_volume = max(0, min(sound_volume, 1))  # Limiter la valeur entre 0 et 1
                    pygame.mixer.music.set_volume(sound_volume)
                    slider_handle_rect.x = slider_rect.x + int(slider_rect.width * sound_volume)

        elif event.type == pygame.MOUSEBUTTONUP:
            slider_dragging = False  # L'utilisateur arrête de maintenir le curseur

        elif event.type == pygame.MOUSEMOTION:
            if slider_dragging:
                mouse_pos = pygame.mouse.get_pos()
                # Vérifier si le curseur est dans les limites du slider
                if slider_rect.collidepoint(mouse_pos):
                    sound_volume = (mouse_pos[0] - slider_rect.x) / slider_rect.width  # Calculer la position relative du curseur
                    sound_volume = max(0, min(sound_volume, 1))  # Limiter la valeur entre 0 et 1
                    pygame.mixer.music.set_volume(sound_volume)
                    slider_handle_rect.x = slider_rect.x + int(slider_rect.width * sound_volume)

        elif event.type == pygame.VIDEORESIZE:
            if not fullscreen:
                LARGEUR_FENETRE, HAUTEUR_FENETRE = event.w, event.h
                screen = pygame.display.set_mode((LARGEUR_FENETRE, HAUTEUR_FENETRE), pygame.RESIZABLE)
                background_image = pygame.transform.scale(background_image, (LARGEUR_FENETRE, HAUTEUR_FENETRE))
                
                # Positionner le slider de manière fixe par rapport à la largeur de l'écran
                slider_rect.x = int(LARGEUR_FENETRE * 0.41)  # Slider à 40% de la largeur de l'écran
                slider_rect.y = int(HAUTEUR_FENETRE * 0.35 )
                slider_handle_rect.x = slider_rect.x + int(slider_rect.width * sound_volume)
                slider_handle_rect.y =  slider_rect.y + slider_rect.height // 2 - slider_handle_rect.height // 2

        # Gestion du mode plein écran
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_f:
                fullscreen = not fullscreen
                if fullscreen:
                    # Passage en plein écran
                    screen = pygame.display.set_mode(monitore_size, pygame.FULLSCREEN)
                    LARGEUR_FENETRE, HAUTEUR_FENETRE = monitore_size  # Mettre à jour les dimensions de l'écran
                else:
                    # Passage en mode fenêtre
                    screen = pygame.display.set_mode((LARGEUR_FENETRE, HAUTEUR_FENETRE), pygame.RESIZABLE)
        
                background_image = pygame.transform.scale(background_image, (LARGEUR_FENETRE, HAUTEUR_FENETRE))

                # Réinitialiser la position du slider et autres éléments en fonction de la taille de la fenêtre
                slider_rect.x = int(LARGEUR_FENETRE * 0.41)
                slider_rect.y = int(HAUTEUR_FENETRE * 0.35)
                slider_handle_rect.x = slider_rect.x + int(slider_rect.width * sound_volume)
                slider_handle_rect.y = slider_rect.y + slider_rect.height // 2 - slider_handle_rect.height // 2

    # Calcul de la position du bouton "RETURN" pour l'adapter à la taille de l'écran
    return_button_y = HAUTEUR_FENETRE - 100  # Placer à 100 pixels du bas
    for rect in return_button_rects:
        rect.y = return_button_y

    # Dessiner
    if default_screen:
        blurred_bg = apply_blur(background_image)
        screen.blit(blurred_bg, (0, 0))
        for surface, rect in zip(title_surfaces + subtitle_surfaces, title_rects + subtitle_rects):
            screen.blit(surface, rect)
        for button_text, surfaces in button_surfaces.items():
            for surface, rect in zip(surfaces, button_rects[button_text]):
                screen.blit(surface, rect)

    elif show_settings:
        blurred_bg = apply_blur(background_image)
        screen.blit(blurred_bg, (0, 0))
        overlay = pygame.Surface((LARGEUR_FENETRE, HAUTEUR_FENETRE), pygame.SRCALPHA)
        overlay.fill(OVERLAY_COLOR)
        screen.blit(overlay, (0, 0))

        # Fenêtre transparente
        settings_window_width, settings_window_height = 875, 625
        settings_window_x = (LARGEUR_FENETRE - settings_window_width) // 2
        settings_window_y = (HAUTEUR_FENETRE - settings_window_height) // 2
        settings_surface = pygame.Surface((settings_window_width, settings_window_height), pygame.SRCALPHA)
        settings_surface.fill((0, 0, 0, 100))  # Fond transparent (alpha 100)
        screen.blit(settings_surface, (settings_window_x, settings_window_y))

        # Bordure noire
        pygame.draw.rect(screen, BLACK, pygame.Rect(settings_window_x, settings_window_y, settings_window_width, settings_window_height), border_radius=30, width=30)

        # Texte "SETTINGS"
        settings_surfaces, settings_rects = create_text_surfaces("SETTINGS", scale_factor_subtitle, 0, settings_window_y + 20, spacing=-25)
        total_width = sum(rect.width for rect in settings_rects) + (len(settings_rects) - 1) * -50
        start_x = settings_window_x + (settings_window_width - total_width) // 2
        for rect in settings_rects:
            rect.x = start_x
            start_x += rect.width - 50
        for surface, rect in zip(settings_surfaces, settings_rects):
            screen.blit(surface, rect)

        # Bouton "RETURN"
        for surface, rect in zip(return_button_surfaces, return_button_rects):
            screen.blit(surface, rect)

        # Ajouter le texte "VOLUME"
        volume_text = "VOLUME"
        volume_surfaces, volume_rects = create_text_surfaces(volume_text, scale_factor_text, -50, settings_window_y + 150, spacing=-30)
        total_volume_width = sum(rect.width for rect in volume_rects) + (len(volume_rects) - 1) * -50
        start_x = settings_window_x + (settings_window_width - total_volume_width) // 2
        for rect in volume_rects:
            rect.x = start_x - 340
            start_x += rect.width - 30
        for surface, rect in zip(volume_surfaces, volume_rects):
            screen.blit(surface, rect)

        # Placer : à côté du texte "VOLUME"
        font_image_scaled = pygame.transform.scale(font_image, (int(font_image.get_width() * scale_factor_text), int(font_image.get_height() * scale_factor_title)))  # Appliquer le scale_factor_text
        font_image_rect = font_image_scaled.get_rect()
        font_image_rect.topleft = (start_x - 310, settings_window_y + 140)  # Ajuster la position selon le texte
        screen.blit(font_image_scaled, font_image_rect)

        # Dessiner le slider
        pygame.draw.rect(screen, SLIDER_BG_COLOR, slider_rect)
        pygame.draw.rect(screen, SLIDER_COLOR, slider_handle_rect)

        # Ajouter le texte "TOUCHES :"
        touches_text = "TOUCHES"
        touches_surfaces, touches_rects = create_text_surfaces(touches_text, scale_factor_text, -50, settings_window_y + 250, spacing=-30)
        total_touches_width = sum(rect.width for rect in touches_rects) + (len(touches_rects) - 1) * -50
        start_x = settings_window_x + (settings_window_width - total_touches_width) // 2
        for rect in touches_rects:
            rect.x = start_x - 340
            start_x += rect.width - 30
        for surface, rect in zip(touches_surfaces, touches_rects):
            screen.blit(surface, rect)

        # Placer : à côté du texte "TOUCHES"
        font_image_scaled = pygame.transform.scale(font_image, (int(font_image.get_width() * scale_factor_text), int(font_image.get_height() * scale_factor_title)))  # Appliquer le scale_factor_text
        font_image_rect = font_image_scaled.get_rect()
        font_image_rect.topleft = (start_x - 310, settings_window_y + 240)  # Ajuster la position selon le texte
        screen.blit(font_image_scaled, font_image_rect)

        # Position de départ pour les contrôles
        control_x = settings_window_x + 350  # Position horizontale des touches
        control_y = settings_window_y + 250  # Position verticale de départ (sous "TOUCHES")
        control_spacing = 75  # Espacement vertical entre chaque ligne

        # Définir les contrôles
        controls = [
            ("DROITE", "D"),
            ("GAUCHE", "Q"),
            ("SAUTER", "ESPACE")
        ]

        for key, action in controls:
            # Afficher la touche
            key_surfaces, key_rects = create_text_surfaces(key, scale_factor_subtext, control_x, control_y, spacing=-20)
            for surface, rect in zip(key_surfaces, key_rects):
                screen.blit(surface, rect)

            # Afficher l'action associée
            action_surfaces, action_rects = create_text_surfaces(action, scale_factor_subtext, control_x + 200, control_y, spacing=-20)
            for surface, rect in zip(action_surfaces, action_rects):
                screen.blit(surface, rect)

            # Avancer vers la ligne suivante
            control_y += control_spacing

    elif show_credits:
        blurred_bg = apply_blur(background_image)
        screen.blit(blurred_bg, (0, 0))
        overlay = pygame.Surface((LARGEUR_FENETRE, HAUTEUR_FENETRE), pygame.SRCALPHA)
        overlay.fill(OVERLAY_COLOR)
        screen.blit(overlay, (0, 0))

        # Mettre à jour la position de chaque ligne
        all_credits_offscreen = True
        for i in range(len(credits_text)):
            credit_positions[i] -= credits_scroll_speed
            if credit_positions[i] + 697 > 0:  # Si la ligne n'est pas encore complètement sortie de l'écran
                all_credits_offscreen = False
            if credit_positions[i] + 697 < 0:  # Si la ligne est sortie de l'écran, on revient à l'écran d'acceuil
                show_credits = False
                default_screen = True

        # Afficher chaque ligne de crédit
        for i, line in enumerate(credits_text):
            credits_surface = credits_font.render(line, True, WHITE)
            credits_rect = credits_surface.get_rect(center=(LARGEUR_FENETRE // 2, credit_positions[i]))
            screen.blit(credits_surface, credits_rect)

    pygame.display.flip()

pygame.quit()
sys.exit()