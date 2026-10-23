import pygame
import sys
pygame.init()
janela = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
dt = 0
pos = pygame.Vector2(40, 300)
dix=1
diy=1
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    janela.fill((255, 255, 255))
    pygame.draw.circle(janela, "red", pos, 40)
    pos.x += (100*dix) * dt
    if (pos.x >= 760):
        dix=-1
    pos.y += (100*diy) * dt
    if (pos.y >= 560):
        diy=-1
    if (pos.x <= 40):
        dix=1
    if (pos.y <=40):
        diy=1
    pygame.display.update()
    dt = clock.tick(60) / 1000
pygame.quit()
sys.exit()