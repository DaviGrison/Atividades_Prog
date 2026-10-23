# Importamos o módulo pygame
import pygame

# Importamos o módulo sys
import sys

# Inicializamos o pygame
pygame.init()

#Variável para controlar se o programa está rodando
running = True

# Criamos a janela, com o tamanho dela
janela = pygame.display.set_mode((500, 500))

# Preenchemos a janela com a cor branca
janela.fill((255, 255, 255))

# Usamos o método draw.rect() para desenhar o retângulo
pygame.draw.rect(janela, (0, 0, 255), [000, 250, 250, 250])
pygame.draw.rect(janela, (0, 255, 0), [250, 000, 250, 250])
pygame.draw.rect(janela, (255, 0, 0), [250, 250, 250, 250])
pygame.draw.rect(janela, (255, 255, 0), [000, 000, 250, 250])

# Atualizamos a janela.
pygame.display.update()

#Verifica se o usuário pressionou o botão de fechar
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()