import pygame

import collision
import player

BULLET_SPEED = 10

pressed = False     # movement.py sets this to True when Space is pressed


class Fight:

    def __init__(self, image="AirChild4.png", health=5, speed=1, start_x=340):
        self.image = pygame.image.load(image)
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.max_health = health
        self.speed = speed
        self.start_x = start_x
        self.rect = pygame.Rect(start_x, 290, 50, 50)
        self.bullets = []     # each one is [rect, direction]
        self.health = health

    def reset(self):
        self.health = self.max_health
        self.rect.x = self.start_x
        self.bullets = []

    def shoot(self):
        if self.rect.x > player.person_rect.x:
            direction = 1
        else:
            direction = -1

        bullet = pygame.Rect(player.person_rect.x + 15, player.person_rect.y + 25, 10, 5)
        self.bullets.append([bullet, direction])
        player.start_shoot()

    def update(self):
        if pressed:
            self.shoot()

        if self.rect.x > player.person_rect.x:
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

        for item in self.bullets[:]:
            bullet, direction = item
            bullet.x += BULLET_SPEED * direction

            if collision.check_collision(bullet, self.rect):
                self.health -= 1
                self.bullets.remove(item)
            elif bullet.x < 0 or bullet.x > 400:
                self.bullets.remove(item)

    def draw(self, window):
        for bullet, direction in self.bullets:
            pygame.draw.rect(window, (255, 255, 0), bullet)

        if not self.won():
            window.blit(self.image, (self.rect.x, self.rect.y))

    def won(self):
        return self.health <= 0

    def lost(self):
        return not self.won() and collision.check_collision(self.rect, player.person_rect)