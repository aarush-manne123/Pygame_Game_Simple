import pygame
import pygame.freetype
import tsk

import level
import portal
import collision
import spikes
import settings
import player
import rock
import background

pygame.init()

window = pygame.display.set_mode([
    settings.screen_width,
    settings.screen_height
])

big_font = pygame.freetype.Font("OpenSans-ExtraBold.ttf", 50)
small_font = pygame.freetype.Font("OpenSans-ExtraBold.ttf", 24)

ground_rect = pygame.Rect(0, 340, 400, 60)

rock_rect = rock.create_rock(50, 50)

frames = 0

def init():
    global running
    running = True
    
    rock.reset_rock(rock_rect, 50, 50)

def play():
    global running

    rock.move_rock(rock_rect)

    # Check death collision
    if collision.check_collision(rock_rect, player.person_rect):
        print("U DIED")
        running = False

    if collision.check_collision(spikes.spike_rect, player.person_rect):
        print("U DIED")
        running = False

    if collision.check_collision(portal.portal_rect, player.person_rect):
        print("Moving to level 4")
        level.next_level()

    # Draw background
    background.draw_background(window)

    spikes.draw_spike(window, settings.spike_color, 300, 320, 20, 60)

    pygame.draw.rect(window, settings.ground_color, ground_rect)

    rock.draw_rock(window, settings.rock_color, rock_rect)
    player.draw_player(window, settings.person_color)
    portal.draw_portal(window, settings.portal_color)

    return running