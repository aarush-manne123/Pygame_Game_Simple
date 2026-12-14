import importlib
import pygame
import player
import cheats
import editor

current_level = 1
LAST_LEVEL = 7      # change this when you add a level

levels = {}
started = None      # the level that has had init() called
game_won = False


def next_level():
    global current_level
    current_level += 1
    player.person_rect.x = 0
    player.person_offset = 0
    player.person_y_offset = 0


def restart():
    global current_level, started, game_won
    game_won = False
    current_level = 1
    started = None

    player.reset_player()


def play_level():
    global started

    # load every level file the first time
    if not levels:
        for number in range(1, LAST_LEVEL + 1):
            levels[number] = importlib.import_module("level_" + str(number))

    if current_level > LAST_LEVEL:
        return False

    # set up a level when you first enter it
    if current_level != started:
        levels[current_level].init()
        started = current_level

    editor.update()
    alive = levels[current_level].play()

    # God mode, or while dragging: ignore deaths (winning still ends the game)
    if not alive and (cheats.god_mode or editor.held) and not game_won:
        levels[current_level].running = True
        alive = True

    return alive