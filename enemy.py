import pygame
import math
import time
import random
from bullet import Bullet

class Enemy:
    def __init__(self, x, y, cube_size, bullet_speed, bullet_size, image, shoot_interval):
        self.x = x
        self.y = y
        self.size = cube_size
        self.bullet_speed = bullet_speed
        self.bullet_size = bullet_size
        self.last_shot_time = 0.0
        self.shoot_interval = shoot_interval
        self.image = pygame.transform.scale(image, (cube_size, cube_size))

    def move_towards(self, target_x, target_y, speed):
        dx = target_x - self.x
        dy = target_y - self.y
        dist = math.hypot(dx, dy)
        if dist > 0:
            dx /= dist
            dy /= dist
            self.x += dx * speed
            self.y += dy * speed

    def shoot(self, player, bullet_image):
        current_time = time.time()
        if current_time - self.last_shot_time >= self.shoot_interval:
            self.last_shot_time = current_time
            
            prediction_time = 0.5
            predicted_x = player.x + player.direction_x * player.speed * prediction_time
            predicted_y = player.y + player.direction_y * player.speed * prediction_time

            center = self.center()
            dx = predicted_x - center[0]
            dy = predicted_y - center[1]
            dist = math.hypot(dx, dy)
            if dist != 0:
                direction_x = dx / dist
                direction_y = dy / dist
                return Bullet(center[0], center[1], direction_x, direction_y, self.bullet_speed, self.bullet_size, bullet_image)
        return None

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

    def rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)
    
    def center(self):
        return self.x + self.size // 2, self.y + self.size // 2