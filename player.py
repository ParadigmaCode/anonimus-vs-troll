import pygame
import time
import math
from bullet import Bullet

class Player:
    def __init__(self, x, y, cube_size, speed, bullet_speed, bullet_size, image):
        self.x = x
        self.y = y
        self.size = cube_size
        self.speed = speed
        self.bullet_speed = bullet_speed
        self.bullet_size = bullet_size
        self.last_shot_time = 0.0
        self.health = 6
        self.is_hit = False
        self.hit_time = 0.0
        self.rect = pygame.Rect(x, y, cube_size, cube_size)
        self.direction_x = 0
        self.direction_y = 0
        self.image = pygame.transform.scale(image, (cube_size, cube_size))

    def move(self, keys, width, height):
        self.direction_x = 0
        self.direction_y = 0

        if keys[pygame.K_w]:
            self.direction_y = -1
        if keys[pygame.K_s]:
            self.direction_y = 1
        if keys[pygame.K_a]:
            self.direction_x = -1
        if keys[pygame.K_d]:
            self.direction_x = 1
        
        self.x += self.direction_x * self.speed
        self.y += self.direction_y * self.speed

        if self.x < 0: self.x = 0
        if self.x > width - self.size: self.x = width - self.size
        if self.y < 0: self.y = 0
        if self.y > height - self.size: self.y = height - self.size

        self.rect.x = self.x
        self.rect.y = self.y

    def shoot(self, mouse_x, mouse_y, bullet_image):
        current_time = time.time()
        if current_time - self.last_shot_time >= 0.6:
            self.last_shot_time = current_time
            center = self.center()
            dx = mouse_x - center[0]
            dy = mouse_y - center[1]
            dist = math.hypot(dx, dy)
            if dist != 0:
                direction_x = dx / dist
                direction_y = dy / dist
                return Bullet(center[0], center[1], direction_x, direction_y, self.bullet_speed, self.bullet_size, bullet_image)
        return None

    def get_damage(self):
        self.health -= 1
        self.is_hit = True
        self.hit_time = time.time()
        if self.health <= 0:
            return True
        return False

    def draw(self, screen, mouse_pos):
        if self.is_hit and time.time() - self.hit_time < 0.2:
            hit_image = pygame.Surface((self.size, self.size))
            hit_image.fill((255, 0, 0))
            screen.blit(hit_image, self.rect)
        else:
            screen.blit(self.image, self.rect)
        
        self.draw_cannon(screen, mouse_pos)
        
        font = pygame.font.Font(None, 24)
        health_text = font.render(f"HP: {self.health}", True, (255, 255, 255))
        screen.blit(health_text, (10, 10))

    def center(self):
        return self.x + self.size // 2, self.y + self.size // 2

    def draw_cannon(self, screen, mouse_pos):
        player_center = self.center()
        mouse_x, mouse_y = mouse_pos
        dx = mouse_x - player_center[0]
        dy = mouse_y - player_center[1]
        dist = math.hypot(dx, dy)
        if dist == 0:
            return
        
        direction_x = dx / dist
        direction_y = dy / dist

        cannon_start_x = player_center[0] + direction_x * (self.size / 2)
        cannon_start_y = player_center[1] + direction_y * (self.size / 2)

        cannon_length = self.size 
        cannon_end_x = player_center[0] + direction_x * cannon_length
        cannon_end_y = player_center[1] + direction_y * cannon_length

        pygame.draw.line(screen, (100, 100, 100), (cannon_start_x, cannon_start_y), (cannon_end_x, cannon_end_y), 5)