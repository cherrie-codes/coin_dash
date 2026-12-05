import os
import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Dash")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")


def load_sprite(filename, size, fallback_color, circle=False):
    path = os.path.join(ASSETS_DIR, filename)
    if os.path.exists(path):
        try:
            img = pygame.image.load(path).convert_alpha()
            return pygame.transform.smoothscale(img, size)
        except pygame.error as err:
            print(f"Could not load {filename}: {err}")
    else:
        print(f"Missing image: {path} (using fallback shape)")

    surf = pygame.Surface(size, pygame.SRCALPHA)
    if circle:
        pygame.draw.ellipse(surf, fallback_color, surf.get_rect())
    else:
        pygame.draw.rect(surf, fallback_color, surf.get_rect(), border_radius=6)
    return surf


player_img = load_sprite("player.png", (40, 40), (80, 200, 120))
coin_img = load_sprite("coin.png", (24, 24), (250, 200, 50), circle=True)
hazard_img = load_sprite("hazard.png", (28, 28), (230, 75, 85))

bg_img = None
bg_path = os.path.join(ASSETS_DIR, "forest.png")
if os.path.exists(bg_path):
    try:
        bg_img = pygame.transform.smoothscale(
            pygame.image.load(bg_path).convert(), (WIDTH, HEIGHT)
        )
    except pygame.error as err:
        print(f"Could not load forest.png: {err}")


def random_pos(margin=40):
    return random.randint(margin, WIDTH - margin), random.randint(margin, HEIGHT - margin)


def make_hazard(player_rect):
    while True:
        x, y = random_pos(50)
        rect = hazard_img.get_rect(topleft=(x, y))
        if not rect.inflate(120, 120).colliderect(player_rect):
            vx = random.choice([-4, -3, 3, 4])
            vy = random.choice([-4, -3, 3, 4])
            return {"rect": rect, "vx": vx, "vy": vy}


def reset_game():
    player = player_img.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    coin = coin_img.get_rect(topleft=random_pos(30))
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
            coin.topleft = random_pos(30)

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

    if bg_img:
        screen.blit(bg_img, (0, 0))
    else:
        screen.fill((167, 226, 177))

    screen.blit(coin_img, coin.topleft)
    for h in hazards:
        screen.blit(hazard_img, h["rect"].topleft)

    if invuln_frames == 0 or (invuln_frames // 6) % 2 == 0:
        screen.blit(player_img, player.topleft)

    hud = font.render(f"Score: {score}   Lives: {lives}", True, (25, 35, 25))
    screen.blit(hud, (16, 16))

    if game_over:
        msg = font.render(f"Game Over! Score: {score} - Press R to Restart", True, (180, 30, 40))
        screen.blit(msg, msg.get_rect(center=(WIDTH // 2, HEIGHT // 2)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()