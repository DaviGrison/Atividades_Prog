import pygame
import sys
import math

pygame.init()

# Criamos a janela, com o tamanho e a cor dela
janela = pygame.display.set_mode((800, 600))

# Definimos um objeto clock (relógio) para controlar o tempo do programa
clock = pygame.time.Clock()

# Uma variável pra controlar o delta time
dt = 0

# Definimos posições e velocidades para os dois círculos
pos1 = pygame.Vector2(40, 300)  # Posição inicial do primeiro círculo
radius1 = 40
velocityX1 = 100  # Velocidade inicial no eixo x (primeiro círculo)

pos2 = pygame.Vector2(400, 300)  # Posição inicial do segundo círculo (meio da tela)
radius2 = 40
velocityY2 = 100  # Velocidade inicial no eixo y (segundo círculo)

# Loop principal
running = True
while running:
    # Verifica se o usuário pressionou o X na janela
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Precisamos preencher a tela com a cor de fundo a cada vez, para "limpar" a tela do frame anterior
    janela.fill((255, 255, 255))

    # Desenha os dois círculos
    pygame.draw.circle(janela, "red", pos1, radius1)
    pygame.draw.circle(janela, "blue", pos2, radius2)  # Cor diferente para distinguir

    # Atualiza a posição do primeiro círculo (movimento horizontal)
    pos1.x += velocityX1 * dt

    # Verifica colisão do primeiro círculo com as bordas esquerda e direita
    if pos1.x + radius1 > janela.get_width():
        velocityX1 = -velocityX1  # Inverte a direção
    if pos1.x - radius1 < 0:
        velocityX1 = -velocityX1  # Inverte a direção

    # Atualiza a posição do segundo círculo (movimento vertical)
    pos2.y += velocityY2 * dt

    # Verifica colisão do segundo círculo com as bordas superior e inferior
    if pos2.y + radius2 > janela.get_height():
        velocityY2 = -velocityY2  # Inverte a direção
    if pos2.y - radius2 < 0:
        velocityY2 = -velocityY2  # Inverte a direção

    # Verifica colisão entre os dois círculos
    distance = math.hypot(pos1.x - pos2.x, pos1.y - pos2.y)  # Distância entre os centros
    if distance < radius1 + radius2:
        # Inverte as velocidades de ambos os círculos
        velocityX1 = -velocityX1
        velocityY2 = -velocityY2

    # Atualizamos a tela
    pygame.display.update()
    # Limita o framerate a 60 FPS
    dt = clock.tick(60) / 1000

pygame.quit()
sys.exit()