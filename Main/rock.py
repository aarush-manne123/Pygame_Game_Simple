import pygame

ROCK_WIDTH = 150
ROCK_HEIGHT = 108   # keeps the 408 x 294 shape

rock_image = pygame.image.load("BigRock.png")
rock_image = pygame.transform.scale(rock_image, (ROCK_WIDTH, ROCK_HEIGHT))

def create_rock(rock_x=20, rock_y=-200, width=150, height=340):
    return pygame.Rect(rock_x, rock_y, ROCK_WIDTH, ROCK_HEIGHT)


def move_rock(rock_rect):
    rock_rect.y += 2

    if rock_rect.y + rock_rect.height >= 340:   # hit the ground
        rock_rect.y = -ROCK_HEIGHT

    return rock_rect

def draw_rock(window, color, rock_rect):
    window.blit(rock_image, (rock_rect.x, rock_rect.y))
    
def reset_rock(rock_rect, rock_x, rock_y):
    rock_rect.x = rock_x
    rock_rect.y = rock_y