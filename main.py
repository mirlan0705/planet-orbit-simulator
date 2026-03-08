import pygame
import random

pygame.init()

width = 800
height = 800

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption(("Planet Orbit Simulator"))
clock = pygame.time.Clock()

star_x = width//2
star_y = height//2

planet_x = 400
planet_y = 200
vx = 3
vy = 0

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0,0,0))

    pygame.draw.circle(screen, (255, 255, 255), (star_x, star_y), 10)
    pygame.draw.circle(screen, (100, 150, 255), (int(planet_x), int(planet_y)), 6)

    planet_x += vx
    planet_y += vy

    pygame.display.flip()
    clock.tick(60)

pygame.quit()