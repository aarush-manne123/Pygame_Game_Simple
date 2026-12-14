
import pygame
import tsk

pygame.init()

person_x = 50
person_y = 284

person_offset = 0
person_y_offset = 0

jumping = False
jump_speed = 1

person_rect = pygame.Rect(person_x, person_y, 40, 56)

walk_image = pygame.image.load("AbeeWalk.png")
walk_image = pygame.transform.scale(walk_image, (40, 56))

jump_image = pygame.image.load("AbeeFlySide.png")
jump_image = pygame.transform.scale(jump_image, (40, 44))

person_offset_num = 5

def move_player():
    global person_offset, person_offset_num

    if tsk.get_key_pressed(pygame.K_RIGHT):
        person_offset += person_offset_num

    if tsk.get_key_pressed(pygame.K_LEFT):
        person_offset -= person_offset_num
    
    if tsk.get_key_pressed(pygame.K_LSHIFT):
        person_offset_num += 1

    person_rect.x = person_x + person_offset

    if person_rect.x < 0:
        person_rect.x = 0
        person_offset = - person_x

    if person_rect.x > 360:
        person_rect.x = 360
        person_offset = 360 - person_x


def jump_player():
    global jumping, jump_speed, person_y_offset

    if jumping:
        person_y_offset += jump_speed
        jump_speed -= 0.7

        if person_y_offset <= 0:
            person_y_offset = 0
            jumping = False

    person_rect.y = person_y - int(person_y_offset)


def start_jump():
    global jumping, jump_speed

#    if not jumping:
    jumping = True
    jump_speed = 10


shoot_timer = 0

shoot_image = pygame.image.load("AbeeKick.png")
shoot_image = pygame.transform.scale(shoot_image, (40, 56))

def start_shoot():
    global shoot_timer
    shoot_timer = 6

def draw_player(window, color):
    global shoot_timer

    if shoot_timer > 0:
        window.blit(shoot_image, (person_rect.x, person_rect.y))
        shoot_timer -= 1
    elif jumping:
        window.blit(jump_image, (person_rect.x, person_rect.y + 12))
    else:
        window.blit(walk_image, (person_rect.x, person_rect.y))
    
def reset_player():
    global person_offset, person_y_offset
    global jumping, jump_speed, person_offset_num

    person_offset = 0
    person_y_offset = 0
    jumping = False
    jump_speed = 1
    person_offset_num = 5

    person_rect.x = person_x
    person_rect.y = person_y
    
    
