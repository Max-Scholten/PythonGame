import pygame
import time

class Bullet:
    def __init__(self, x, y, color=(255, 255, 255)):
        self.rect = pygame.Rect(x, y, 10, 5)
        self.color = color
        self.speed = 10

    def update(self, screen):
        self.rect.x += self.speed
        pygame.draw.rect(screen, self.color, self.rect)


class Player:
    def __init__(self, x, y, color=(0, 255, 0), shoot_cooldown=0.3):
        self.rect = pygame.Rect(x, y, 40, 40)
        self.color = color
        self.speed = 5
        self.bullets = []

        # Shooting cooldown
        self.shoot_cooldown = shoot_cooldown
        self.last_shot_time = 0

    def move_up(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.rect.y = 0

    def move_down(self):
        self.rect.y += self.speed
        if self.rect.y > 600 - self.rect.height:
            self.rect.y = 600 - self.rect.height

    def shoot(self):
        current_time = time.time()
        if (current_time - self.last_shot_time) >= self.shoot_cooldown:
            bullet = Bullet(self.rect.right, self.rect.centery, color=self.color)
            self.bullets.append(bullet)
            self.last_shot_time = current_time

    def update(self, screen):
        # Draw player
        pygame.draw.rect(screen, self.color, self.rect)

        # Update & draw bullets
        for bullet in self.bullets[:]:
            bullet.update(screen)
            if bullet.rect.x > 800:  # Screen width
                self.bullets.remove(bullet)
