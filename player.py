import pygame

class Bullet:
    def __init__(self, x, y, color=(255, 255, 255)):
        self.rect = pygame.Rect(x, y, 10, 5)
        self.color = color
        self.speed = 10

    def update(self, screen):
        self.rect.x += self.speed
        pygame.draw.rect(screen, self.color, self.rect)


class Player:
    def __init__(self, x, y, color=(0, 255, 0)):
        self.rect = pygame.Rect(x, y, 40, 40)
        self.color = color
        self.speed = 5
        self.bullets = []

    def move_up(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.rect.y = 0

    def move_down(self):
        self.rect.y += self.speed
        if self.rect.y > 600 - self.rect.height:  # schermhoogte 600
            self.rect.y = 600 - self.rect.height

    def shoot(self):
        bullet = Bullet(self.rect.right, self.rect.centery, color=self.color)
        self.bullets.append(bullet)

    def update(self, screen):
        # teken speler
        pygame.draw.rect(screen, self.color, self.rect)

        # update & teken kogels
        for bullet in self.bullets[:]:
            bullet.update(screen)
            if bullet.rect.x > 800:  # schermbreedte 800
                self.bullets.remove(bullet)
