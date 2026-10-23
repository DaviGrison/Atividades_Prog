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

# Usamos o método draw.circle() para desenhar o círculo
pygame.draw.circle(janela, "green", [300, 300], 300, 0)
pygame.draw.rect(janela, (255,255,0), [125, 100, 500, 400])


# Atualizamos a janela.
pygame.display.update()

#Verifica se o usuário pressionou o botão de fechar
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()