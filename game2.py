import pygame
import sys

pygame.init()
W, H = 800, 600
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Task 2")
clock = pygame.time.Clock()

x, y = W // 2, H // 2
r = 30
dx, dy = 5, 5

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    x += dx
    y += dy

    if x - r <= 0 or x + r >= W:
        dx = -dx
    if y - r <= 0 or y + r >= H:
        dy = -dy

    screen.fill((0, 0, 0))
    pygame.draw.circle(screen, (255, 100, 50), (x, y), r)
    pygame.display.flip()
    clock.tick(60)