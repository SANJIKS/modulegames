import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Task 1")

colors = {"blue": (0, 0, 255), "red": (255, 0, 0), "green": (0, 255, 0), "yellow": (255, 255, 0)}
color_cycle = list(colors.values())
current = 0
screen.fill(color_cycle[current])

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            current = (current + 1) % len(color_cycle)
            screen.fill(color_cycle[current])
    pygame.display.flip()