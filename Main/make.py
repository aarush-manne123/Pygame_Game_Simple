# Level builder. A level file only needs to say what goes in the level.
import pygame
import pygame.freetype

import background
import collision
import level
import player
import settings
import shoot

pygame.init()

window = pygame.display.set_mode([settings.screen_width, settings.screen_height])

big_font = pygame.freetype.Font("OpenSans-ExtraBold.ttf", 50)
small_font = pygame.freetype.Font("OpenSans-ExtraBold.ttf", 24)

GROUND_Y = 340


class Thing:
    """Anything with a picture and a hitbox."""

    def __init__(self, image, x, y, width, height, speed=0, health=1):
        self.image = pygame.transform.scale(pygame.image.load(image), (width, height))
        self.rect = pygame.Rect(x, y, width, height)
        self.start_x = x
        self.start_y = y
        self.speed = speed
        self.max_health = health
        self.reset()

    def reset(self):
        self.rect.x = self.start_x
        self.rect.y = self.start_y
        self.health = self.max_health

    def touching(self, rect):
        return collision.check_collision(self.rect, rect)

    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Stage:
    def __init__(self):
        self.spikes = []
        self.rocks = []
        self.enemies = []
        self.bullets = []     # each one is [rect, direction]
        self.door = None
        self.final = False

    # ----- commands you use in a level file -----

    def spike(self, x, y=320, width=27, height=20, image="TentGreen.png"):
        self.spikes.append(Thing(image, x, y, width, height))

    def rock(self, x, y=-100, width=150, height=108, speed=2, image="BigRock.png"):
        self.rocks.append(Thing(image, x, y, width, height, speed))

    def enemy(self, x=340, y=290, width=50, height=50, health=5, speed=1, image="AirChild4.png"):
        self.enemies.append(Thing(image, x, y, width, height, speed, health))

    def portal(self, x=350, y=280, final=False):
        self.door = pygame.Rect(x, y, 30, 60)
        self.final = final    # True = touching it wins the game

    # ----- used by WHYNOT.py -----

    def init(self):
        self.bullets = []
        for thing in self.rocks + self.enemies:
            thing.reset()

    def play(self):
        me = player.person_rect
        alive = [enemy for enemy in self.enemies if enemy.health > 0]

        for rock in self.rocks:
            rock.rect.y += rock.speed
            if rock.rect.y + rock.rect.height >= GROUND_Y:
                rock.rect.y = -rock.rect.height

        for enemy in alive:
            if enemy.rect.x > me.x:
                enemy.rect.x -= enemy.speed
            else:
                enemy.rect.x += enemy.speed

        # Space fires one bullet at the closest enemy
        if shoot.pressed and alive:
            closest = alive[0]
            for enemy in alive:
                if abs(enemy.rect.x - me.x) < abs(closest.rect.x - me.x):
                    closest = enemy
            direction = 1 if closest.rect.x > me.x else -1
            self.bullets.append([pygame.Rect(me.x + 15, me.y + 25, 10, 5), direction])
            player.start_shoot()

        for item in self.bullets[:]:
            bullet, direction = item
            bullet.x += shoot.BULLET_SPEED * direction

            hit = False
            for enemy in alive:
                if enemy.health > 0 and enemy.touching(bullet):
                    enemy.health -= 1
                    hit = True
                    break

            if hit or bullet.x < 0 or bullet.x > 400:
                self.bullets.remove(item)

        alive = [enemy for enemy in self.enemies if enemy.health > 0]
        door_open = self.door is not None and not alive   # opens when enemies are gone

        # Draw
        background.draw_background(window)
        for spike in self.spikes:
            spike.draw()
        pygame.draw.rect(window, settings.ground_color, pygame.Rect(0, GROUND_Y, 400, 60))
        if door_open:
            pygame.draw.rect(window, settings.portal_color, self.door)
        for enemy in alive:
            enemy.draw()
        for bullet, direction in self.bullets:
            pygame.draw.rect(window, (255, 255, 0), bullet)
        player.draw_player(window, settings.person_color)
        for rock in self.rocks:
            rock.draw()

        for thing in self.spikes + self.rocks + alive:
            if thing.touching(me):
                print("U DIED")
                return False

        if door_open and collision.check_collision(self.door, me):
            if not self.final:
                level.next_level()
                return True

            big_font.fgcolor = (255, 255, 255)
            small_font.fgcolor = (255, 255, 255)
            big_font.render_to(window, (70, 100), "YOU WIN!")
            small_font.render_to(window, (85, 180), "Press Y to play again")
            return False

        return True