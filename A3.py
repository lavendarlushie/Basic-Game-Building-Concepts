import pygame

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Color Change on Boundary")

BLUE = (0, 0, 255)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

x = 300
y = 200
size = 50
color = BLUE
speed = 5

def move_sprite(keys, x, y):
    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed
    if keys[pygame.K_UP]:
        y -= speed
    if keys[pygame.K_DOWN]:
        y += speed
    return x, y

def check_boundary(x, y, size):
    if x <= 0 or x + size >= WIDTH or y <= 0 or y + size >= HEIGHT:
        return RED
    else:
        return BLUE

def draw_sprite(x, y, color):
    pygame.draw.rect(screen, color, (x, y, size, size))

def main():
    global x, y, color
    running = True
    while running:
        screen.fill(WHITE)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        keys = pygame.key.get_pressed()
        x, y = move_sprite(keys, x, y)
        color = check_boundary(x, y, size)
        draw_sprite(x, y, color)
        pygame.display.update()
    pygame.quit()

main()
