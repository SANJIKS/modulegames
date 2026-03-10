import pygame
import sys
import random

pygame.init()
pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
W, H = 800, 600
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Task 5")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

try:
    shoot_snd = pygame.mixer.Sound("deagle.mp3")
    has_sound = True
except Exception:
    has_sound = False

def make_beep(freq, dur, vol=0.3):
    import numpy as np
    sr = 22050
    return pygame.sndarray.make_sound(
        (vol * 32767 * np.sin(2 * np.pi * freq * np.linspace(0, dur, int(sr*dur)))).astype(np.int16)
    )

try:
    hit_snd = make_beep(220, 0.3)
    has_hit_sound = True
except Exception:
    has_hit_sound = False

score = 0
px = W // 2
bullets = []
planes = []
plane_timer = 0

def spawn_plane():
    return [random.randint(20, W-20), -30, random.randint(2, 4)]

for _ in range(4):
    p = spawn_plane()
    p[1] = random.randint(0, H//2)
    planes.append(p)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            bullets.append([px, H - 50])
            if has_sound:
                shoot_snd.play()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:  px = max(20, px - 5)
    if keys[pygame.K_RIGHT]: px = min(W - 20, px + 5)

    bullets = [[b[0], b[1]-10] for b in bullets if b[1] > 0]

    plane_timer += 1
    if plane_timer > 60:
        planes.append(spawn_plane())
        plane_timer = 0

    for p in planes:
        p[1] += p[2]
    planes = [p for p in planes if p[1] < H + 30]

    to_remove_b = set()
    to_remove_p = set()
    for bi, b in enumerate(bullets):
        for pi, p in enumerate(planes):
            if abs(b[0]-p[0]) < 25 and abs(b[1]-p[1]) < 20:
                to_remove_b.add(bi)
                to_remove_p.add(pi)
                score += 1
                if has_hit_sound:
                    hit_snd.play()

    bullets = [b for i,b in enumerate(bullets) if i not in to_remove_b]
    planes  = [p for i,p in enumerate(planes)  if i not in to_remove_p]
    for pi in to_remove_p:
        planes.append(spawn_plane())

    screen.fill((10, 10, 40))

    pygame.draw.polygon(screen, (50, 200, 100), [
        (px, H-60), (px-20, H-30), (px+20, H-30)
    ])

    for b in bullets:
        pygame.draw.rect(screen, (255, 255, 0), (b[0]-3, b[1]-8, 6, 16))

    for p in planes:
        pygame.draw.polygon(screen, (220, 80, 80), [
            (p[0], p[1]+15), (p[0]-25, p[1]-10), (p[0]+25, p[1]-10)
        ])

    screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))
    pygame.display.flip()
    clock.tick(60)