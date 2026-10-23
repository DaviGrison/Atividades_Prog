# Importamos o módulo pygame
import pygame

# Importamos o módulo sys
import sys

# Inicializamos o pygame
pygame.init()

#Variável para controlar se o programa está rodando
running = True

# Criamos a janela, com o tamanho dela
janela = pygame.display.set_mode((600, 600))

# Preenchemos a janela com a cor branca
janela.fill((255, 255, 255))

# Usamos o método draw.rect() para desenhar o retângulo
pygame.draw.rect(janela, (0, 255, 0), [000, 300, 290, 290])
pygame.draw.rect(janela, (255, 0, 0), [300, 000, 290, 290])
pygame.draw.rect(janela, (255, 255, 0), [300, 300, 290, 290])
pygame.draw.rect(janela, (0, 0, 255), [000, 000, 290, 290])

# Atualizamos a janela.
pygame.display.update()

#Verifica se o usuário pressionou o botão de fechar
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()