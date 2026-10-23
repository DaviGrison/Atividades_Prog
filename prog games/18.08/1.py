# Importamos o módulo pygame
import pygame

# Importamos o módulo system
import sys

# Inicializamos o pygame
pygame.init()

#Variável para controlar se o programa está rodando
running = True

# Criamos a janela, com o tamanho dela
janela = pygame.display.set_mode((400, 400))

# Preenchemos a janela com a cor branca
janela.fill((0, 0, 0))

# Usamos o método draw.circle() para desenhar o círculo
pygame.draw.circle(janela, "red", [200, 100], 75, 0)
pygame.draw.circle(janela, "red", [100, 300], 75, 0)
pygame.draw.circle(janela, "red", [300, 300], 75, 0)

# Atualizamos a janela.
pygame.display.update()

#Verifica se o usuário pressionou o botão de fechar
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()