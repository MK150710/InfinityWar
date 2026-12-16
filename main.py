import pygame
import sys

pygame.init()

SCALE = 0.6 
WIDTH = int(1280 * SCALE)
HEIGHT = int(720 * SCALE)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("FIGHT THANOS")

def play_game():
    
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
    # ThorSelect = pygame.transform.scale(pygame.image.load("assets/Initial/Thor.png").convert_alpha(), (boxWidth, boxHeight))

    characters = [
        {"name" : "IronMan", "rect": box1, "image": TonySelect},
        # {"name" : "Thor", "rect": box2, "image": ThorSelect},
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
                return False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for char in characters:
                    if char["rect"].collidepoint(mouse):
                        chosen = char["name"]
                        print(f"Chosen: {chosen}")
                        selecting = False

                        # Fade effect
                        fade = 255
                        while fade > 0 and running:
                            screen.blit(background, (0, 0))
                            darkBG.set_alpha(fade)
                            screen.blit(darkBG, (0, 0))
                            pygame.display.flip()
                            clock.tick(30)
                            fade -= 8 
                        break
                if not selecting:
                    break

        if not selecting:
            continue

        screen.blit(darkBG, (0, 0))

        for char in characters:
            rect = char["rect"]
            screen.blit(char["image"], rect.topleft)
            border_color = (255, 215, 0) if rect.collidepoint(mouse) else (255, 255, 255)
            pygame.draw.rect(screen, border_color, rect, 4)

        pygame.display.flip()
        clock.tick(30)

    if running:
        charWidth = 200
        charHeight = 200

        Thanos1 = pygame.transform.scale(pygame.image.load("assets/Thanos/Frame1.png").convert_alpha(), (charWidth, charHeight))
        Thanos2 = pygame.transform.scale(pygame.image.load("assets/Thanos/Frame2.png").convert_alpha(), (charWidth, charHeight))
        Thanos3 = pygame.transform.scale(pygame.image.load("assets/Thanos/Frame3.png").convert_alpha(), (charWidth, charHeight))
        Char1 = pygame.transform.scale(pygame.image.load(f"assets/{chosen}/Frame1.png").convert_alpha(), (charWidth, charHeight))
        Char2 = pygame.transform.scale(pygame.image.load(f"assets/{chosen}/Frame2.png").convert_alpha(), (charWidth, charHeight))
        Char3 = pygame.transform.scale(pygame.image.load(f"assets/{chosen}/Frame3.png").convert_alpha(), (charWidth, charHeight))

        shield = None
        if chosen == "Cap":
            shield = pygame.transform.scale(pygame.image.load("assets/Cap/Shield.png").convert_alpha(), (150, 150))

    animCount = 0
    WXI = 0.2 
    WXF = 0.8 
    HXI = 0.9
    HXF = 0.97
    DIFF = (WXF - WXI) / 4

    barCenter = WIDTH * ((WXI + WXF) / 2)
    xSlide = barCenter
    vel = 20
    spK = 0.0075
    disp = 0
    shoot = False
    pauseTime = 30

    MAX_HEALTH = 100.0
    bigMacHealth = 100.0
    hbWidth = 200
    hbHeight = 20
    hbX = 540
    hbY = 25

    tries = 0
    won = False

    while running:
        slideRad = int((HEIGHT * (HXF - HXI)) * 0.75) 

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not shoot and pauseTime == 0:
                    shoot = True
                    animCount = 0

                    tries += 1
                    
                    raw_disp = xSlide - barCenter
                    if raw_disp > 0:
                        edge_disp = raw_disp - slideRad
                    elif raw_disp < 0:
                        edge_disp = raw_disp + slideRad
                    else:
                        edge_disp = 0
                    
                    if edge_disp != 0:
                        damage = max(10.0, 50.0 - abs(edge_disp) * 0.5)
                        bigMacHealth = max(0.0, bigMacHealth - damage)
                        if bigMacHealth <= 0:
                            won = True
                            break
                elif event.key == pygame.K_w:
                    mods = pygame.key.get_mods()
                    if mods & pygame.KMOD_LCTRL:
                        return False

        screen.blit(background, (0, 0))

        pygame.draw.line(screen, (0, 0, 0), (WIDTH * WXI, HEIGHT * HXI), (WIDTH * WXF, HEIGHT * HXI), 4)
        pygame.draw.line(screen, (0, 0, 0), (WIDTH * WXI, HEIGHT * HXI), (WIDTH * WXI, HEIGHT * HXF), 4)
        pygame.draw.line(screen, (0, 0, 0), (WIDTH * WXI, HEIGHT * HXF), (WIDTH * WXF, HEIGHT * HXF), 4)
        pygame.draw.line(screen, (0, 0, 0), (WIDTH * WXF, HEIGHT * HXI), (WIDTH * WXF, HEIGHT * HXF), 4)
        pygame.draw.line(screen, (0, 0, 0), (WIDTH * (WXI + DIFF), HEIGHT * HXI), (WIDTH * (WXI + DIFF), HEIGHT * HXF), 4)
        pygame.draw.line(screen, (0, 0, 0), (WIDTH * (WXI + DIFF * 2), HEIGHT * HXI), (WIDTH * (WXI + DIFF * 2), HEIGHT * HXF), 4)
        pygame.draw.line(screen, (0, 0, 0), (WIDTH * (WXI + DIFF * 3), HEIGHT * HXI), (WIDTH * (WXI + DIFF * 3), HEIGHT * HXF), 4)

        if shoot:
            animCount += 1
            frame = (animCount // 10) % 3
            if frame == 0:
                screen.blit(Char1, (0, 50))
                screen.blit(Thanos1, (540, 50))
            elif frame == 1:
                screen.blit(Char2, (0, 50))
                screen.blit(Thanos1, (540, 50))
            else:
                t_frame = Thanos3 if won else Thanos2
                screen.blit(Char3, (0, 50))
                screen.blit(t_frame, (540, 50))
                if chosen == "Cap" and shield:
                    screen.blit(shield, (450, 50))
                
            if animCount >= 30:
                shoot = False
                animCount = 0
                pauseTime = 30  
                if won:
                    break
        else:
            screen.blit(Char1, (0, 50))
            screen.blit(Thanos1, (540, 50))
                
        if not shoot:
            disp = xSlide - barCenter
            acc = -spK * disp
            vel += acc
            xSlide += vel
            
        if pauseTime > 0:
            pauseTime -= 1
            if pauseTime == 0 and won:
                running = False
        
        ySlide = HEIGHT * ((HXI + HXF) / 2)
        pygame.draw.circle(screen, (255, 50, 50), (int(xSlide), int(ySlide)), slideRad, 5)

        pygame.draw.rect(screen, (200, 0, 0), (hbX, hbY, hbWidth, hbHeight))
        currentHPWidth = int(hbWidth * (bigMacHealth / MAX_HEALTH))
        if currentHPWidth > 0:
            pygame.draw.rect(screen, (0, 200, 0), (hbX, hbY, currentHPWidth, hbHeight))
        pygame.draw.rect(screen, (0, 0, 0), (hbX, hbY, hbWidth, hbHeight), 2)

        pygame.display.flip()
        clock.tick(30)

    if won:
        fontL = pygame.font.SysFont(None, int(50 * SCALE * 2))
        fontS = pygame.font.SysFont(None, int(30 * SCALE * 2))
        fontD = pygame.font.SysFont("segoeui,arial,helvetica", int(12 * SCALE * 2))
        inp = True
        again = False
        while inp:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                elif event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        again = True
                        inp = False
                    else:
                        inp = False

            screen.blit(darkBG, (0, 0))

            text_over = fontL.render("GAME OVER", True, (255, 50, 50))
            text_tries = fontS.render(f"You finished thanos in {tries} tries! Well done!", True, (255, 255, 255))
            text_prompt = fontS.render("Press Enter/Space to Play Again, or any other key to Exit", True, (200, 200, 200))
            text_disclaimer = fontD.render("Disclaimer: This project is not affiliated in any way with Avengers or Marvel Studios. It is purely a fan based project. ", True, (255, 255, 255))

            screen.blit(text_over, (WIDTH // 2 - text_over.get_width() // 2, HEIGHT // 3))
            screen.blit(text_tries, (WIDTH // 2 - text_tries.get_width() // 2, HEIGHT // 3 + 70))
            screen.blit(text_prompt, (WIDTH // 2 - text_prompt.get_width() // 2, HEIGHT // 3 + 130))
            screen.blit(text_disclaimer, (WIDTH // 2 - text_prompt.get_width() // 2, HEIGHT // 3 + 200))

            pygame.display.flip()
            clock.tick(30)

        return again
    
    return False


if __name__ == "__main__":
    while True:
        again = play_game()
        if not again:
            break
pygame.quit()
sys.exit()