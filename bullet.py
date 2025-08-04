import pygame
import math

class Bullet:
    def __init__(self, x, y, direction_x, direction_y, speed, size, image):
        self.x = x
        self.y = y
        self.direction_x = direction_x
        self.direction_y = direction_y
        self.speed = speed
        self.size = size
        self.rect = pygame.Rect(x, y, size, size)
        self.image = pygame.transform.scale(image, (size, size))

    def move(self):
        self.x += self.direction_x * self.speed
        self.y += self.direction_y * self.speed
        self.rect.x = self.x
        self.rect.y = self.y

    def draw(self, screen):
        screen.blit(self.image, self.rect)