
import pygame

portal_rect = pygame.Rect(350, 280, 30, 60)

def draw_portal(window, color):
    pygame.draw.rect(
        window,
        color,
        portal_rect
    )