import pygame, sys
pygame.init()
WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

x, y, vx = WIDTH//2, HEIGHT//2, 200

while True:
    dt = clock.tick(60) / 1000.0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:  x -= vx * dt
    if keys[pygame.K_RIGHT]: x += vx * dt
    if keys[pygame.K_UP]:  y -= vx * dt
    if keys[pygame.K_DOWN]:  y += vx * dt

    screen.fill((30, 30, 40))
    pygame.draw.rect(screen, (200,200,50), (x-20, y-10, 40, 40))
    pygame.display.flip()
