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
                # Main game
                pass
            elif event.key == pygame.K_w:
                mods = pygame.key.get_mods()
                if mods & pygame.KMOD_LCTRL:
                    running = False

    screen.blit(background, (0, 0))
    # Bar scale units for easy iteration
    WXI = 0.1 # start width
    WXF = 0.9 # end width
    HXI = 0.9
    HXF = 0.97
    #MAIN BOX
    pygame.draw.line(screen, (0, 0, 0),(WIDTH*WXI, HEIGHT*HXI),(WIDTH*WXF, HEIGHT*HXI),4)
    pygame.draw.line(screen, (0, 0, 0),(WIDTH*WXI, HEIGHT*HXI),(WIDTH*WXI, HEIGHT*HXF),4)
    pygame.draw.line(screen, (0, 0, 0),(WIDTH*WXI, HEIGHT*HXF),(WIDTH*WXF, HEIGHT*HXF),4)
    pygame.draw.line(screen, (0, 0, 0),(WIDTH*WXF, HEIGHT*HXI),(WIDTH*WXF, HEIGHT*HXF),4)
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()

