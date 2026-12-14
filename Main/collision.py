import pygame
import player

def check_collision(rect1, rect2 = player.person_rect):
    """Checks whether two rectangles overlap."""
    return (
        rect1.x < rect2.x + rect2.width and
        rect1.x + rect1.width > rect2.x and
        rect1.y < rect2.y + rect2.height and
        rect1.y + rect1.height > rect2.y
    )


def check_ground_collision(player_rect = player.person_rect, ground_rect = False):
    """Checks whether the player is touching the ground."""
    
    if not ground_rect:
        print("Ground_Rect was not defined")
    return (
        player_rect.bottom >= ground_rect.top and
        player_rect.right > ground_rect.left and
        player_rect.left < ground_rect.right
    )


def check_point_collision(rect, point):
    """Checks whether a point is inside a rectangle."""
    return (
        rect.left <= point[0] <= rect.right and
        rect.top <= point[1] <= rect.bottom
    )


def check_circle_collision(circle1, circle2):
    """Checks collision between two circles."""
    x1, y1, r1 = circle1
    x2, y2, r2 = circle2

    distance_squared = (x2 - x1)**2 + (y2 - y1)**2

    return distance_squared <= (r1 + r2)**2
