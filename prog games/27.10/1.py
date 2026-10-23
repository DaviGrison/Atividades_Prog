# Pong Game
import pygame

# criamos variáveis contendo as cores que vamos usar no game
BLACK = pygame.Color(0, 0, 0)
WHITE = pygame.Color(255, 255, 255)

pygame.init()
screen = pygame.display.set_mode((640, 480))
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

# game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # movimentação da bolinha no eixo x
    square.move_ip(velocity_x * dt, 0)

    # movimentação dos pads pelo teclado
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        left_pad.y -= 600 * dt
    if keys[pygame.K_s]:
        left_pad.y += 600 * dt
    if keys[pygame.K_a]:
        left_pad.x -= 600 * dt
    if keys[pygame.K_d]:
        left_pad.x += 600 * dt
    if keys[pygame.K_UP]:
        right_pad.y -= 600 * dt
    if keys[pygame.K_DOWN]:
        right_pad.y += 600 * dt
    if keys[pygame.K_LEFT]:
        right_pad.x -= 600 * dt
    if keys[pygame.K_RIGHT]:
        right_pad.x += 600 * dt

    # checa por colisão com os pads
    if square.colliderect(left_pad) or square.colliderect(right_pad):
        velocity_x = -velocity_x

    screen.fill(BLACK)

    # desenha a bolinha e os pads
    pygame.draw.rect(screen, WHITE, square)
    pygame.draw.rect(screen, WHITE, left_pad)
    pygame.draw.rect(screen, WHITE, right_pad)

    pygame.display.flip()
    dt = clock.tick(120) / 1000

pygame.quit()