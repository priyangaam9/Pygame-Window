import pygame
pygame.init()
window = pygame.display.set_mode((500,500))
pygame.display.set_caption("Basic Pygame Activity")
image = pygame.image.load("a.jpg")
image = pygame.transform.scale(image,(100,100))
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    window.blit(image,(120,150))
    pygame.display.flip()
pygame.quit()