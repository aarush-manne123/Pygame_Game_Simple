
import pygame

import level
import settings
import movement
import cheats

pygame.init()

running = True
playing = True

while playing:
    if cheats.is_open:
        playing = cheats.update()
        pygame.display.flip()

    elif running:
        playing = movement.move()
        running = level.play_level()
        pygame.display.flip()

    else:
        # Dead or finished: wait for Y to restart
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                playing = False

            if event.type == pygame.KEYDOWN and event.key == pygame.K_y:
                level.restart()
                running = True

    pygame.time.wait(settings.game_speed)
