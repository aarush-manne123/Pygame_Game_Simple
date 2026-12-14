import pygame

background_image = pygame.image.load("Grass.jpg")
background_image = pygame.transform.scale(background_image, (604, 340))

def draw_background(window):
    window.blit(background_image, (-102, 0))