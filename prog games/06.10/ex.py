import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
player_size = 100  # Tamanho do quadrado (largura e altura)

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("black")

    # Desenha o quadrado na posição player_pos
    # A posição do retângulo é ajustada para que player_pos seja o centro do quadrado
    pygame.draw.rect(screen, (0, 0, 255), [player_pos.x - player_size / 2, player_pos.y - player_size / 2, player_size, player_size])

    # Captura as teclas pressionadas
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] or keys[pygame.K_UP]:
        player_pos.y -= 300 * dt
    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        player_pos.y += 300 * dt
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        player_pos.x += 300 * dt

    # Limita a posição do quadrado para não sair da tela
    half_size = player_size / 2
    if player_pos.x - half_size < 0:
        player_pos.x = half_size  # Limite à esquerda
    if player_pos.x + half_size > screen.get_width():
        player_pos.x = screen.get_width() - half_size  # Limite à direita
    if player_pos.y - half_size < 0:
        player_pos.y = half_size  # Limite no topo
    if player_pos.y + half_size > screen.get_height():
        player_pos.y = screen.get_height() - half_size  # Limite na base

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-independent physics
    dt = clock.tick(60) / 1000

pygame.quit()