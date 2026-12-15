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

darkBG = background.copy()
darkBG.fill((80, 80, 80), special_flags=pygame.BLEND_RGB_MULT)

boxWidth = int(WIDTH * 0.22)
boxHeight = int(HEIGHT * 0.65)
boxY = int(HEIGHT * 0.2)

box1 = pygame.Rect(int(WIDTH * 0.12), boxY, boxWidth, boxHeight)
box2 = pygame.Rect(int(WIDTH * 0.39), boxY, boxWidth, boxHeight)
box3 = pygame.Rect(int(WIDTH * 0.66), boxY, boxWidth, boxHeight)

TonySelect = pygame.transform.scale(pygame.image.load("assets/Initial/IronMan.png").convert_alpha(), (boxWidth, boxHeight))
CapSelect = pygame.transform.scale(pygame.image.load("assets/Initial/Cap.png").convert_alpha(), (boxWidth, boxHeight))
ThorSelect = pygame.transform.scale(pygame.image.load("assets/Initial/Thor.png").convert_alpha(), (boxWidth, boxHeight))

characters = [
    {"name" : "IronMan", "rect": box1, "image": TonySelect},
    {"name" : "Thor", "rect": box2, "image": ThorSelect},
    {"name" : "Cap", "rect": box3, "image": CapSelect},
]


clock = pygame.time.Clock()
chosen = None
selecting = True
running = True

while selecting:
    mouse = pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and (event.key == pygame.K_w and (pygame.key.get_mods() & pygame.KMOD_LCTRL))):
            running = False
            selecting = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for char in characters:
                if char["rect"].collidepoint(mouse):
                    chosen = char["name"]
                    print(f"Chosen: {chosen}")
                    selecting = False

                    # Gonna try a cool fading effect
                    fade = 255
                    while fade > 0 and running:

                        screen.blit(background, (0, 0))
                        darkBG.set_alpha(fade)
                        screen.blit(darkBG, (0, 0))
                        pygame.display.flip()
                        clock.tick(60)
                        fade -= 8  # Controls fade speed
                    break
            if not selecting:
                break

    if not selecting:
        continue

    screen.blit(darkBG, (0, 0))

    for char in characters:
        rect = char["rect"]
        screen.blit(char["image"], rect.topleft)
        border_color = (255, 215, 0) if rect.collidepoint(mouse) else (255, 255, 255) # Dam thast coool
        pygame.draw.rect(screen, border_color, rect, 4)

    pygame.display.flip()
    clock.tick(60)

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
    WXI = 0.2 # start width
    WXF = 0.81 # end width
    HXI = 0.9
    HXF = 0.97
    #MAIN BOX
    pygame.draw.line(screen, (0, 0, 0),(WIDTH*WXI, HEIGHT*HXI),(WIDTH*WXF, HEIGHT*HXI),4)
    pygame.draw.line(screen, (0, 0, 0),(WIDTH*WXI, HEIGHT*HXI),(WIDTH*WXI, HEIGHT*HXF),4)
    pygame.draw.line(screen, (0, 0, 0),(WIDTH*WXI, HEIGHT*HXF),(WIDTH*WXF, HEIGHT*HXF),4)
    pygame.draw.line(screen, (0, 0, 0),(WIDTH*WXF, HEIGHT*HXI),(WIDTH*WXF, HEIGHT*HXF),4)

    charWidth = 200
    charHeight = 200

    Thanos1 = pygame.transform.scale(pygame.image.load("assets/Thanos/Frame1.png").convert_alpha(), (charWidth, charHeight))
    Thanos2 = pygame.transform.scale(pygame.image.load("assets/Thanos/Frame2.png").convert_alpha(), (charWidth, charHeight))
    Char1 = pygame.transform.scale(pygame.image.load(f"assets/{chosen}/Frame1.png").convert_alpha(), (charWidth, charHeight))
    Char2 = pygame.transform.scale(pygame.image.load(f"assets/{chosen}/Frame2.png").convert_alpha(), (charWidth, charHeight))
    Char3 = pygame.transform.scale(pygame.image.load(f"assets/{chosen}/Frame3.png").convert_alpha(), (charWidth, charHeight))
    screen.blit(Thanos1, (540, 50) )
    screen.blit(Char1, (0, 50))
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()