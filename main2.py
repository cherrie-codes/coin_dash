import random
import pygame
import os

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Dash - Graphic Overhaul")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Dash")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)


def random_pos(margin=40):
    return random.randint(margin, WIDTH - margin), random.randint(margin, HEIGHT - margin)


def make_hazard(player_rect):
    while True:
        x, y = random_pos(50)
        rect = pygame.Rect(x, y, 28, 28)
        if not rect.inflate(120, 120).colliderect(player_rect):
            vx = random.choice([-4, -3, 3, 4])
            vy = random.choice([-4, -3, 3, 4])
            return {"rect": rect, "vx": vx, "vy": vy}


def reset_game():
    player = pygame.Rect(WIDTH // 2 - 20, HEIGHT // 2 - 20, 40, 40)
    coin = pygame.Rect(*random_pos(30), 24, 24)
    hazards = [make_hazard(player) for _ in range(3)]
    return player, coin, hazards, 0, 3, 0, False


player, coin, hazards, score, lives, invuln_frames, game_over = reset_game()
speed = 6

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and game_over and event.key == pygame.K_r:
            player, coin, hazards, score, lives, invuln_frames, game_over = reset_game()

    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x -= speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x += speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y -= speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y += speed

        player.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))

        if invuln_frames > 0:
            invuln_frames -= 1

        if player.colliderect(coin):
            score += 1
            coin.x, coin.y = random_pos(30)

        for h in hazards:
            rect = h["rect"]
            rect.x += h["vx"]
            rect.y += h["vy"]

            if rect.left <= 0 or rect.right >= WIDTH:
                h["vx"] *= -1
            if rect.top <= 0 or rect.bottom >= HEIGHT:
                h["vy"] *= -1

            if invuln_frames == 0 and player.colliderect(rect):
                lives -= 1
                invuln_frames = 60
                if lives <= 0:
                    game_over = True
                break

    screen.fill((24, 28, 36))
    pygame.draw.ellipse(screen, (250, 200, 50), coin)

    for h in hazards:
        pygame.draw.rect(screen, (230, 75, 85), h["rect"], border_radius=5)

    if invuln_frames == 0 or (invuln_frames // 6) % 2 == 0:
        pygame.draw.rect(screen, (80, 200, 120), player, border_radius=6)

    hud = font.render(f"Score: {score}   Lives: {lives}", True, (240, 240, 240))
    screen.blit(hud, (16, 16))

    if game_over:
        msg = font.render(f"Game Over! Score: {score} - Press R to Restart", True, (255, 220, 120))
        screen.blit(msg, msg.get_rect(center=(WIDTH // 2, HEIGHT // 2)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()