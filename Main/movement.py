import pygame
import player
import shoot
import cheats
import editor

def move():
    playing = True
    shoot.pressed = False

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            playing = False

        if event.type == pygame.MOUSEBUTTONDOWN and cheats.move_things:
            editor.grab(event.pos)

        if event.type == pygame.MOUSEBUTTONUP:
            editor.release()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                cheats.jump()

            if event.key == pygame.K_c:
                cheats.is_open = True

            if event.key == pygame.K_SPACE:
                shoot.pressed = True
                
    cheats.apply_speed()
    player.move_player()
    player.jump_player()

    return playing