# importamos o módulo pygame e o inicializamos
import pygame
pygame.init()

# variáveis para o tamanho da tela
screen_x = 800
screen_y = 200

# raio do círculo
raio = 40

# criamos a janela, com o tamanho e a cor dela
janela = pygame.display.set_mode((screen_x, screen_y))

# definimos um objeto clock (relógio) para controlar o tempo do programa 
# (movimento é posição mudando ao longo do tempo!
clock = pygame.time.Clock()

# uma variável pra controlar o delta time
dt = 0

running = True

# variáveis para controle da direção do círculo
dir_x = 1
dir_y = 1

# criamos um vetor com a posição do círculo (x,y)
pos = pygame.Vector2(raio, screen_y // 2)

while running:
    # verifica se o usuário pressionou o X na janela
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # precisamos preencher a tela com a cor de fundo a cada vez, para "limpar" a tela
    janela.fill((255, 255, 255))
    pygame.draw.circle(janela, "red", pos, raio)
    
    # verificamos se bateu do lado direito ou esquerdo da tela
    if pos.x > (screen_x - raio): dir_x = -1
    elif pos.x < raio: dir_x = 1

    # verificamos se bateu em cima ou embaixo na tela
    if pos.y > (screen_y - raio): dir_y = -1
    elif pos.y < raio: dir_y = 1
    
    # movemos o círculo na direção correta
    pos.x += 100 * dt * dir_x
    pos.y += 100 * dt * dir_y

    # atualizamos a tela
    pygame.display.update()
    # limita o framerate a 60 FPS
    dt = clock.tick(60) / 1000
pygame.quit()