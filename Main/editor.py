# Drag things around with the mouse (turn on "Move things" in the cheat board)
import pygame

import level
import player

GROUND_Y = 340
FALL_SPEED = 6

held = None         # the thing being dragged: (kind, rect)
grab_x = 0
grab_y = 0
falling = []        # enemies and spikes that were dropped in the air


def things():
    """Everything you can grab in the current level."""
    current = level.levels.get(level.current_level)
    found = [("player", player.person_rect)]

    if hasattr(current, "fight") and current.fight.health > 0:
        found.append(("enemy", current.fight.rect))

    if hasattr(current, "stage"):
        for enemy in current.stage.enemies:
            if enemy.health > 0:
                found.append(("enemy", enemy.rect))
        for spike in current.stage.spikes:
            found.append(("spike", spike.rect))
        for rock in current.stage.rocks:
            found.append(("rock", rock.rect))

    if hasattr(current, "rock_rect"):
        found.append(("rock", current.rock_rect))

    return found


def grab(pos):
    global held, grab_x, grab_y

    for kind, rect in things():
        if rect.x <= pos[0] <= rect.x + rect.width and rect.y <= pos[1] <= rect.y + rect.height:
            held = (kind, rect)
            grab_x = pos[0] - rect.x
            grab_y = pos[1] - rect.y
            return


def release():
    global held

    if held and held[0] in ("enemy", "spike"):
        falling.append(held[1])

    held = None


def update():
    global held

    if held:
        kind, rect = held

        if not any(other is rect for name, other in things()):
            held = None     # the level changed
            return

        mouse_x, mouse_y = pygame.mouse.get_pos()
        rect.x = max(0, min(400 - rect.width, mouse_x - grab_x))
        rect.y = min(GROUND_Y - rect.height - 4, mouse_y - grab_y)

        if kind == "player":
            # tell player.py where you are, so gravity takes over when you let go
            player.person_offset = rect.x - player.person_x
            player.person_y_offset = max(0, player.person_y - rect.y)
            player.jumping = True
            player.jump_speed = 0

    # gravity for dropped enemies and spikes
    for rect in falling[:]:
        if held and held[1] is rect:
            continue

        rect.y = min(rect.y + FALL_SPEED, GROUND_Y - rect.height)

        if rect.y + rect.height >= GROUND_Y:
            falling.remove(rect)