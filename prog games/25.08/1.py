# Importamos o módulo pygame
import pygame

# Importamos o módulo system
import sys

# Inicializamos o pygame
pygame.init()

#Variável para controlar se o programa está rodando
running = True

# Criamos a janela, com o tamanho dela
janela = pygame.display.set_mode((600, 600))

# Preenchemos a janela com a cor branca
janela.fill((255, 255, 255))

# Usamos o método draw.polygon() para desenhar um polígono (3 pontos)
pygame.draw.polygon(janela, (255, 0, 0), [[300, 0], [100, 300], [500, 300]])
pygame.draw.polygon(janela, (0, 255, 0), [[500, 200], [250, 300], [250, 50]])
pygame.draw.polygon(janela, (255, 0, 0), [[50, 50], [50, 300], [250, 50]])
pygame.draw.polygon(janela, (255, 0, 0), [[50, 50], [50, 300], [250, 50]])
pygame.draw.polygon(janela, (255, 0, 0), [[50, 50], [50, 300], [250, 50]])
pygame.draw.polygon(janela, (255, 0, 0), [[50, 50], [50, 300], [250, 50]])

# Atualizamos a janela.
pygame.display.update()

#Verifica se o usuário pressionou o botão de fechar
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()