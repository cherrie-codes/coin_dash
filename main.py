import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Dash")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)


def random_coin_pos():
    return random.randint(30, WIDTH - 30), random.randint(30, HEIGHT - 30)


player = pygame.Rect(WIDTH // 2 - 20, HEIGHT // 2 - 20, 40, 40)
coin = pygame.Rect(*random_coin_pos(), 24, 24)
speed = 6
score = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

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

    if player.colliderect(coin):
        score += 1
        coin.x, coin.y = random_coin_pos()

    screen.fill((24, 28, 36))
    pygame.draw.rect(screen, (80, 200, 120), player, border_radius=6)
    pygame.draw.ellipse(screen, (250, 200, 50), coin)

    score_surf = font.render(f"Score: {score}", True, (240, 240, 240))
    screen.blit(score_surf, (16, 16))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()