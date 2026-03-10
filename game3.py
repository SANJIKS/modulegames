import pygame
import sys

pygame.init()
W, H = 800, 600
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Task 3")
clock = pygame.time.Clock()

x, y = W // 2, H // 2
r = 30
speed = 5

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:  x = max(r, x - speed)
    if keys[pygame.K_RIGHT]: x = min(W - r, x + speed)
    if keys[pygame.K_UP]:    y = max(r, y - speed)
    if keys[pygame.K_DOWN]:  y = min(H - r, y + speed)

    screen.fill((30, 30, 30))
    pygame.draw.circle(screen, (50, 200, 255), (x, y), r)
    pygame.display.flip()
    clock.tick(60)