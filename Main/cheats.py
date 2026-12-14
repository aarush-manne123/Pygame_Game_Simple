# Cheat board: press C to open or close it
import pygame

import level
import player

is_open = False
selected = 0

infinite_jump = False
god_mode = False
speed = 5           # 5 is normal
jump_power = 10     # 10 is normal
move_things = False

NAMES = ["Infinite jump", "God mode", "Speed", "Jump power", "Move things", "Skip level"]


def jump():
    if infinite_jump:
        player.jumping = False      # lets you jump again in mid-air

    was_jumping = player.jumping
    player.start_jump()

    if not was_jumping:
        player.jump_speed = jump_power


def apply_speed():
    if speed != 5:
        player.person_offset_num = speed


def change(step):
    global infinite_jump, god_mode, speed, jump_power, move_things, is_open

    if selected == 0:
        infinite_jump = not infinite_jump
    elif selected == 1:
        god_mode = not god_mode
    elif selected == 2:
        speed = min(30, max(1, speed + step))
        player.person_offset_num = speed
    elif selected == 3:
        jump_power = min(25, max(5, jump_power + step))
    elif selected == 4:
        move_things = not move_things
    elif selected == 5 and step > 0 and level.current_level < level.LAST_LEVEL:
        level.next_level()
        is_open = False


def update():
    global is_open, selected
    playing = True

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            playing = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                is_open = False
            elif event.key == pygame.K_UP:
                selected = (selected - 1) % len(NAMES)
            elif event.key == pygame.K_DOWN:
                selected = (selected + 1) % len(NAMES)
            elif event.key == pygame.K_LEFT:
                change(-1)
            elif event.key == pygame.K_RIGHT:
                change(1)

    draw()
    return playing


def write(words, x, y, color):
    import make     # borrow the window and font the levels already made
    make.small_font.fgcolor = color
    make.small_font.render_to(make.window, (x, y), words)


def draw():
    import make

    green = (0, 255, 140)
    white = (255, 255, 255)
    yellow = (255, 230, 0)

    # green border with a dark panel inside
    pygame.draw.rect(make.window, green, pygame.Rect(27, 37, 346, 286))
    pygame.draw.rect(make.window, (15, 20, 30), pygame.Rect(30, 40, 340, 280))

    write("CHEAT BOARD", 110, 55, green)

    values = [
        "ON" if infinite_jump else "OFF",
        "ON" if god_mode else "OFF",
        "< " + str(speed) + " >",
        "< " + str(jump_power) + " >",
        "ON" if move_things else "OFF",
        ">>",
    ]

    for i in range(len(NAMES)):
        y = 95 + i * 30
        color = white

        if i == selected:
            pygame.draw.rect(make.window, (45, 60, 90), pygame.Rect(40, y - 5, 320, 29))
            color = yellow

        write(NAMES[i], 50, y, color)
        write(values[i], 280, y, color)

    write("Arrows: pick/change", 75, 280, green)