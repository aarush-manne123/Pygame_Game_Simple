import pygame
import pygame.freetype

import collision
import settings
import player
import background
import shoot
import level

pygame.init()

window = pygame.display.set_mode([
    settings.screen_width,
    settings.screen_height
])

big_font = pygame.freetype.Font("OpenSans-ExtraBold.ttf", 50)
small_font = pygame.freetype.Font("OpenSans-ExtraBold.ttf", 24)

ground_rect = pygame.Rect(0, 340, 400, 60)

fight = shoot.Fight(image="AirChild4.png", health=5, speed=1)


def init():
    global running
    running = True
    fight.reset()


def play():
    global running

    fight.update()

    # Draw
    background.draw_background(window)
    pygame.draw.rect(window, settings.ground_color, ground_rect)

    fight.draw(window)
    player.draw_player(window, settings.person_color)

    if fight.won():
        print("Moving to level 5")
        level.next_level()

    if fight.lost():
        print("U DIED")
        running = False

    return running