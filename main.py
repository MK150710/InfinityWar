import pygame
import sys

pygame.init()

SCALE = 0.6 
WIDTH = 1280 * SCALE
HEIGHT = 720 * SCALE

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("FIGHT THANOS")

loadedImage = pygame.image.load("assets/background.png").convert()

background = pygame.transform.scale(loadedImage, (WIDTH, HEIGHT))

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # Main game button
                pass
            elif event.key == pygame.K_w:
                mods = pygame.key.get_mods()
                if mods & pygame.KMOD_LCTRL:
                    running = False

    screen.blit(background, (0, 0))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()

