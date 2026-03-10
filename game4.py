import pygame
import sys
import random

pygame.init()
W, H = 800, 600
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Task 4")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

pr = 20
px, py = W // 2, H // 2
speed = 5
score = 0

def rand_target():
    return [random.randint(15, W-15), random.randint(50, H-15), 15]

targets = [rand_target() for _ in range(5)]

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:  px = max(pr, px - speed)
    if keys[pygame.K_RIGHT]: px = min(W - pr, px + speed)
    if keys[pygame.K_UP]:    py = max(pr, py - speed)
    if keys[pygame.K_DOWN]:  py = min(H - pr, py + speed)

    for t in targets:
        dist = ((px - t[0])**2 + (py - t[1])**2) ** 0.5
        if dist < pr + t[2]:
            score += 1
            t[0] = random.randint(15, W-15)
            t[1] = random.randint(50, H-15)

    screen.fill((20, 20, 20))
    for t in targets:
        pygame.draw.circle(screen, (255, 220, 0), (t[0], t[1]), t[2])
    pygame.draw.circle(screen, (50, 200, 255), (px, py), pr)
    screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))
    pygame.display.flip()
    clock.tick(60)