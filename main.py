# pylint: disable=no-member
import pygame

pygame.init()

window = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
x = 100
y = 100

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    window.fill((0, 0, 0))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        y -= 1
    if keys[pygame.K_s]:
        y += 1
    if keys[pygame.K_a]:
        x -= 1
    if keys[pygame.K_d]:
        x += 1

    pygame.draw.rect(window, (255, 0, 0), (x, y, 100, 100))
    pygame.display.flip()
    
    clock.tick(60)

pygame.quit()