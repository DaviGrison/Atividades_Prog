# Pong Game
import pygame

# criamos variáveis contendo as cores que vamos usar no game
BLACK = pygame.Color(0, 0, 0)
WHITE = pygame.Color(255, 255, 255)

pygame.init()
screen_x= 640
screen_y =480
screen = pygame.display.set_mode((screen_x, screen_y))
pygame.display.set_caption('Pong Game')
clock = pygame.time.Clock()
running = True
dt = 0

# cria o Rect para a "bolinha" que se movimenta na tela
square = pygame.Rect(300, 230, 10, 10)

# cria os Rects para os pads
left_pad = pygame.Rect(20, 210, 20, 60)
right_pad = pygame.Rect(600, 210, 20, 60)

# velocidade da bolinha (pixels por segundo)
velocity_x = 150.0
velocity_y= 150.0
# game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # movimentação da bolinha no eixo x
    square.move_ip(velocity_x * dt, velocity_y * dt)

    # movimentação dos pads pelo teclado
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        left_pad.y -= 600 * dt
    if keys[pygame.K_s]:
        left_pad.y += 600 * dt
    if keys[pygame.K_UP]:
        right_pad.y -= 600 * dt
    if keys[pygame.K_DOWN]:
        right_pad.y += 600 * dt
    

    # checa por colisão com os pads
    if square.colliderect(left_pad) or square.colliderect(right_pad):
        velocity_x = -velocity_x

    # checa colisão com as bordas da tela e inverte as velocidades
    # usa propriedades do Rect para ficar claro (right, left, top, bottom)
    if square.right >= screen_x or square.left <= 0:
        velocity_x = -velocity_x

    if square.bottom >= screen_y or square.top <= 0:
        velocity_y = -velocity_y

    left_pad.top = max(left_pad.top, 0)
    left_pad.bottom = min(left_pad.bottom, screen_y)
    right_pad.top = max(right_pad.top, 0)
    right_pad.bottom = min(right_pad.bottom, screen_y)

    
    screen.fill(BLACK)

    # desenha a bolinha e os pads
    pygame.draw.rect(screen, WHITE, square)
    pygame.draw.rect(screen, WHITE, left_pad)
    pygame.draw.rect(screen, WHITE, right_pad)

    pygame.display.flip()
    dt = clock.tick(60) / 1000

pygame.quit()