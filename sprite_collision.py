
import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Background with Rectangular Sprite")

background = pygame.image.load("background.png")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))
player = pygame.Rect(100, 100, 50, 50)

RED = (255, 0, 0)
speed = 5
running = True
while running:    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= speed

    if keys[pygame.K_RIGHT]:
        player.x += speed

    if keys[pygame.K_UP]:
        player.y -= speed

    if keys[pygame.K_DOWN]:
        player.y += speed
 
    screen.blit(background, (0, 0))  
    pygame.draw.rect(screen, RED, player)  
    pygame.display.update()
    pygame.time.Clock().tick(60)

pygame.quit()
