import pygame

spike_image = pygame.image.load("TentGreen.png")
spike_image = pygame.transform.scale(spike_image, (27, 20))
spike_rect = pygame.Rect(0, 0, 0, 0)

def draw_spike(window, color, x=300, y=320, width=20, length=60):
    global spike_rect

    spike_rect = pygame.Rect(x, y, 27, 20)

    window.blit(spike_image, (x, y))