# Importamos o módulo pygame e o inicializamos
import pygame
import sys

pygame.init()

# Criamos a janela, com o tamanho e a cor dela
janela = pygame.display.set_mode((800, 600))

# Definimos um objeto clock (relógio) para controlar o tempo do programa
clock = pygame.time.Clock()

# Uma variável pra controlar o delta time
dt = 0

# Criamos um vetor para armazenar a posição do círculo (x,y)
pos = pygame.Vector2(40, 300)

# Definimos o raio do círculo e a velocidade inicial no eixo x
radius = 40
velocityX = 100  # Velocidade inicial (positiva = move para a direita)

# Loop principal
running = True
while running:
    # Verifica se o usuário pressionou o X na janela
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Precisamos preencher a tela com a cor de fundo a cada vez, para "limpar" a tela do frame anterior
    janela.fill((255, 255, 255))
    pygame.draw.circle(janela, "red", pos, radius)

    # Atualiza a posição do círculo com base na velocidade e no delta time
    pos.x += velocityX * dt

    # Verifica colisão com a borda direita
    if pos.x + radius > janela.get_width():
        velocityX = -velocityX  # Inverte a direção
    # Verifica colisão com a borda esquerda
    if pos.x - radius < 0:
        velocityX = -velocityX  # Inverte a direção

    # Atualizamos a tela
    pygame.display.update()
    # Limita o framerate a 60 FPS
    dt = clock.tick(60) / 1000

pygame.quit()
sys.exit()