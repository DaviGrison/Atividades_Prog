# Pong Game
import pygame
import random

#criamos variáveis contendo as cores que vamos usar no game
BLACK = pygame.Color(0, 0, 0)
WHITE = pygame.Color(255, 255, 255)

pygame.init()
screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption('Pong Game')
clock = pygame.time.Clock()
running = True
dt = 0

#armazena a posição do centro da tela
center_x = screen.get_width() / 2
center_y = screen.get_height() / 2

# cria o Rect para a "bolinha" que se movimenta na tela
square = pygame.Rect(center_x, center_y, 10, 10)

# cria os Rects para os pads
left_pad = pygame.Rect(20, 210, 20, 60)
right_pad = pygame.Rect(600, 210, 20, 60)

# velocidade da bolinha
velocity_x = 150
velocity_y = 150

# velocidade dos pads
pad_velocity = 200

# score - fonte e variáveis
p1_score = 0
p2_score = 0
font = pygame.font.SysFont("Arial", 36)
score_text = font.render(f"{p1_score} - {p2_score}", True, WHITE)

# game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        left_pad.move_ip(0, -pad_velocity * dt)
    if keys[pygame.K_s]:
        left_pad.move_ip(0, pad_velocity * dt)
    if keys[pygame.K_UP]:
        right_pad.move_ip(0, -pad_velocity * dt)
    if keys[pygame.K_DOWN]:
        right_pad.move_ip(0, pad_velocity * dt)

    # movimentação da bolinha nos eixos x e y
    square.move_ip(velocity_x * dt, velocity_y * dt)

    # checa por colisão da bolinha com os pads
    if square.colliderect(left_pad) or square.colliderect(right_pad):
      velocity_x = -velocity_x
    
    #checa colisão da bolinha com o topo e embaixo da tela
    if square.top< 0 or square.bottom > screen.get_height():
        velocity_y = -velocity_y
    
    # colisão dos pads com topo e baixo da tela
    left_pad.top = max(left_pad.top, 0)
    left_pad.bottom = min(left_pad.bottom, screen.get_height())
    right_pad.top = max(right_pad.top, 0)
    right_pad.bottom = min(right_pad.bottom, screen.get_height())
    
    #bolinha ultrapassa os limites direito e esquerdo da tela
    if square.left < - (screen.get_width() / 5):
        square = pygame.Rect(center_x, center_y, 10, 10)
        velocity_x = random.choice([-velocity_x, velocity_x])
        velocity_y = random.choice([-velocity_y, velocity_y])
        p2_score += 1
        
    if square.right > screen.get_width() * 1.2:
        square = pygame.Rect(300, 230, 10, 10)
        velocity_x = random.choice([-velocity_x, velocity_x])
        velocity_y = random.choice([-velocity_y, velocity_y])
        p1_score += 1

    # desenha a bolinha e os pads nas novas posições
    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, square)
    pygame.draw.rect(screen, WHITE, left_pad)
    pygame.draw.rect(screen, WHITE, right_pad)
    score_text = font.render(f"{p1_score} - {p2_score}", True, WHITE)
    screen.blit(score_text, (screen.get_width()/2 - score_text.get_width()/2, 20))

    pygame.display.flip()
    dt = clock.tick(60) / 1000

pygame.quit()