import pygame
import sys
import random
import os
import math
import time

from config import load_config
from player import Player
from enemy import Enemy
from bullet import Bullet

def main():
    cfg = load_config()

    pygame.init()
    if cfg["fullscreen"]:
        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    else:
        screen = pygame.display.set_mode((800, 600))
    width, height = screen.get_size()
    pygame.display.set_caption("Куб vs Враги")
    clock = pygame.time.Clock()
    
    try:
        player_image = pygame.image.load(os.path.join("assets", "player.png")).convert_alpha()
        enemy_image = pygame.image.load(os.path.join("assets", "enemy.png")).convert_alpha()
        player_bullet_image = pygame.image.load(os.path.join("assets", "player_bullet.png")).convert_alpha()
        enemy_bullet_image = pygame.image.load(os.path.join("assets", "enemy_bullet.png")).convert_alpha()
    except pygame.error as e:
        print(f"Ошибка загрузки изображений: {e}")
        print("Пожалуйста, убедитесь, что в папке 'assets' есть файлы 'player.png', 'enemy.png', 'player_bullet.png' и 'enemy_bullet.png'.")
        return

    player = None
    enemies = []
    player_bullets = []
    enemy_bullets = []

    def reset_game():
        nonlocal player, enemies, player_bullets, enemy_bullets
        player = Player(width // 2, height // 2, cfg["cube_size"], cfg["player_speed"], cfg["player_bullet_speed"], cfg["player_bullet_size"], player_image)
        enemies = []
        enemy_count = random.randint(cfg["min_enemy_count"], cfg["max_enemy_count"])
        for _ in range(enemy_count):
            ex = random.randint(100, width - 100)
            ey = random.randint(100, height - 100)
            enemies.append(Enemy(ex, ey, cfg["cube_size"], cfg["enemy_bullet_speed"], cfg["enemy_bullet_size"], enemy_image, cfg["shoot_interval"]))
        player_bullets = []
        enemy_bullets = []
    
    reset_game()

    running = True
    while running:
        clock.tick(60)
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_h:
                    reset_game()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 3:
                    new_bullet = player.shoot(mouse_pos[0], mouse_pos[1], player_bullet_image)
                    if new_bullet:
                        player_bullets.append(new_bullet)

        keys = pygame.key.get_pressed()
        player.move(keys, width, height)

        for i, enemy in enumerate(enemies):
            for j, other_enemy in enumerate(enemies):
                if i == j:
                    continue
                
                dx = enemy.x - other_enemy.x
                dy = enemy.y - other_enemy.y
                distance = math.hypot(dx, dy)
                
                min_distance = enemy.size + cfg["min_distance"]
                if distance < min_distance:
                    if distance == 0:
                        enemy.x += random.uniform(-1, 1)
                        enemy.y += random.uniform(-1, 1)
                    else:
                        overlap = min_distance - distance
                        enemy.x += (dx / distance) * overlap * 0.5
                        enemy.y += (dy / distance) * overlap * 0.5

            new_bullet = enemy.shoot(player, enemy_bullet_image)
            if new_bullet:
                enemy_bullets.append(new_bullet)
            enemy.move_towards(player.center()[0], player.center()[1], cfg["enemy_speed"])
            

        player_bullets_to_remove = []
        enemies_to_remove = []
        
        for bullet in player_bullets:
            bullet.move()
            if not screen.get_rect().colliderect(bullet.rect):
                player_bullets_to_remove.append(bullet)
                continue

            for enemy in enemies:
                if bullet.rect.colliderect(enemy.rect()):
                    player_bullets_to_remove.append(bullet)
                    enemies_to_remove.append(enemy)
                    break
        
        player_bullets = [b for b in player_bullets if b not in player_bullets_to_remove]
        enemies = [e for e in enemies if e not in enemies_to_remove]

        enemy_bullets_to_remove = []
        for bullet in enemy_bullets:
            bullet.move()
            if not screen.get_rect().colliderect(bullet.rect):
                enemy_bullets_to_remove.append(bullet)
                continue

            if bullet.rect.colliderect(player.rect):
                enemy_bullets_to_remove.append(bullet)
                if player.get_damage():
                    reset_game()
        
        enemy_bullets = [b for b in enemy_bullets if b not in enemy_bullets_to_remove]

        screen.fill((30, 30, 30))
        player.draw(screen, mouse_pos)
        
        for enemy in enemies:
            enemy.draw(screen)

        for bullet in player_bullets:
            bullet.draw(screen)
        
        for bullet in enemy_bullets:
            bullet.draw(screen)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()