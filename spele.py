# ==============================================================================
# MONĒTU VĀCĒJS v0.1 (Sākuma spēle 10. klasei ar Pygame)
# ==============================================================================
# Pirms palaišanas terminālī uzinstalē pygame:
#     python -m pip install pygame
# Vadība: bultiņu taustiņi (← ↑ ↓ →). Mērķis: savākt dzeltenās monētas!
# ==============================================================================

import pygame
import random

pygame.init()

# --- 1. IESTATĪJUMI (DROŠI MAINI ŠĪS VĒRTĪBAS!) ---
PLATUMS = 600
AUGSTUMS = 400
FONA_KRASA = (26, 45, 50)        # Tumši zils fons (R, G, B)
TEKSTA_KRASA = (255, 255, 255)   # Balts teksts
UZVARAS_KRASA = (255, 215, 0)    # Uzvaras krāsa
ATRUMS = 5                       # Spēlētāja kustības ātrums

# Fona mūzikas ielāde un palaišana bezgalīgā ciklā (-1)
pygame.mixer.music.load("muzika.wav")
pygame.mixer.music.set_volume(0.3)  # Skaļums no 0.0 līdz 1.0 (30%, lai nav pārāk skaļi)
pygame.mixer.music.play(-1)

# --- 2. LOGA UN OBJEKTU IZVEIDE ---
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Monētu vācējs v0.1")
pulkstenis = pygame.time.Clock()
fonts = pygame.font.Font("Minecraft.ttf", 24)
mazais_fonts = pygame.font.Font("Minecraft.ttf", 16)

# Fona bilde
bilde_fons = pygame.image.load("back.png")
bilde_fons = pygame.transform.scale(bilde_fons, (PLATUMS, AUGSTUMS))

# Spēlētāja bilde 
bilde_speletajs = pygame.image.load("maiss.png")
bilde_speletajs = pygame.transform.scale(bilde_speletajs, (70, 70))

# monētas bilde 
bilde_moneta = pygame.image.load("moneta.png")
bilde_moneta = pygame.transform.scale(bilde_moneta, (70, 130))

# sķērslis bilde
bilde_skerslis = pygame.image.load("skerslis.png")
bilde_skerslis = pygame.transform.scale(bilde_skerslis, (50, 50))

# Spēlētājs, sķērslis un monēta kā taisnstūri: (x, y, platums, augstums)
speletajs = pygame.Rect(280, 180, 40, 40)
moneta = pygame.Rect(random.randint(20, PLATUMS - 45), random.randint(50, AUGSTUMS - 45), 50, 30)
skerslis = pygame.Rect(random.randint(20, PLATUMS - 65), random.randint(50, AUGSTUMS - 65), 50, 50)
skerslis1 = pygame.Rect(random.randint(20, PLATUMS - 65), random.randint(50, AUGSTUMS - 65), 50, 50)

# ŠĶĒRŠĻU kustības ātrumi
skerslis_x = 3
skerslis_y = 2

skerslis1_x = -3
skerslis1_y = 2

punkti = 0

# --- 3. GALVENAIS SPĒLES CIKLS ---
darbojas = True
while darbojas:
    # A) Notikumu pārbaude (loga aizvēršana)
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    # B) Spēlētāja kustība ar bultiņām (un loga robežu pārbaude)
    taustini = pygame.key.get_pressed()
    if taustini[pygame.K_LEFT] and speletajs.left > 0:
        speletajs.x -= ATRUMS
    if taustini[pygame.K_RIGHT] and speletajs.right < PLATUMS:
        speletajs.x += ATRUMS
    if taustini[pygame.K_UP] and speletajs.top > 0:
        speletajs.y -= ATRUMS
    if taustini[pygame.K_DOWN] and speletajs.bottom < AUGSTUMS:
        speletajs.y += ATRUMS

    skerslis.x += skerslis_x
    skerslis.y += skerslis_y
    if skerslis.left <= 0 or skerslis.right >= PLATUMS:
        skerslis_x = -skerslis_x  # Maina virzienu pa X asi
    if skerslis.top <= 0 or skerslis.bottom >= AUGSTUMS:
        skerslis_y = -skerslis_y  # Maina virzienu pa Y asi

    skerslis1.x += skerslis1_x
    skerslis1.y += skerslis1_y
    if skerslis1.left <= 0 or skerslis1.right >= PLATUMS:
        skerslis1_x = -skerslis1_x
    if skerslis1.top <= 0 or skerslis1.bottom >= AUGSTUMS:
        skerslis1_y = -skerslis1_y

    # C) Sadursmes pārbaude: vai spēlētājs pieskārās monētai?
    if speletajs.colliderect(moneta):
        punkti += 1
        moneta.x = random.randint(20, PLATUMS - 45)
        moneta.y = random.randint(50, AUGSTUMS - 45)

        skerslis.x = random.randint(20, PLATUMS - 65) # Tā lai šķēršļa pozīcija mainās arī pēc monētas savākšanas
        skerslis.y = random.randint(50, AUGSTUMS - 65)

        skerslis1.x = random.randint(20, PLATUMS - 65)
        skerslis1.y = random.randint(50, AUGSTUMS - 65)
        
    # D) Zīmēšana uz ekrāna
    ekrans.fill(FONA_KRASA)
    ekrans.blit(bilde_fons, (0, 0))
    norade = mazais_fonts.render("controls - arrows | Goal - 10p", True, (200, 200, 200))

    # Bonuss - šķērslis
    if speletajs.colliderect(skerslis) and punkti > 0:
        punkti -= 1
        skerslis.x = random.randint(20, PLATUMS - 65)
        skerslis.y = random.randint(50, AUGSTUMS - 65)

        skerslis1.x = random.randint(20, PLATUMS - 65)
        skerslis1.y = random.randint(50, AUGSTUMS - 65)
    elif speletajs.colliderect(skerslis1) and punkti > 0:
        punkti -= 1
        skerslis.x = random.randint(20, PLATUMS - 65)
        skerslis.y = random.randint(50, AUGSTUMS - 65)
        
        skerslis1.x = random.randint(20, PLATUMS - 65)
        skerslis1.y = random.randint(50, AUGSTUMS - 65)

    # ŠĶērsli
    ekrans.blit(bilde_skerslis, skerslis)
    ekrans.blit(bilde_skerslis, skerslis1)
    # Monēta
    ekrans.blit(bilde_moneta, moneta)
    # Spēlētājs 
    ekrans.blit(bilde_speletajs, speletajs)


    teksts = fonts.render(f"Points: {punkti}", True, TEKSTA_KRASA)
    ekrans.blit(teksts, (15, 12))

    # Uzvaras paziņojums
    if punkti >= 10:
        skerslis_x = 0
        skerslis_y = 0
        skerslis1_x = 0
        skerslis1_y = 0

        ATRUMS = 0

        uzvara = fonts.render("YOU WIN!", True, UZVARAS_KRASA)
        ekrans.blit(uzvara, (PLATUMS // 2 - 60, AUGSTUMS // 2 - 45))

        meginat = fonts.render(" OR PRESS SPACE TO TRY AGAIN", True, UZVARAS_KRASA)
        ekrans.blit(meginat, (PLATUMS // 2 - 220, AUGSTUMS // 2 + 40))
        # sākšana no jauna
        if taustini[pygame.K_SPACE]:
            punkti = 0
            speletajs.x = 280
            speletajs.y = 180
            moneta.x = random.randint(20, PLATUMS - 45)
            moneta.y = random.randint(50, AUGSTUMS - 45)
            skerslis.x = random.randint(20, PLATUMS - 65)
            skerslis.y = random.randint(50, AUGSTUMS - 65)
            skerslis1.x = random.randint(20, PLATUMS - 65)
            skerslis1.y = random.randint(50, AUGSTUMS - 65)
            skerslis_x = 3
            skerslis_y = 2
            skerslis1_x = -3
            skerslis1_y = 2
            ATRUUMS = 5

        # iziešana no spēles
        iziet = fonts.render("PRESS ESC TO EXIT", True, UZVARAS_KRASA)
        ekrans.blit(iziet, (PLATUMS // 2 - 130, AUGSTUMS // 2 + 5))
        if taustini[pygame.K_ESCAPE]:
            darbojas = False
        
    pygame.display.flip()
    pulkstenis.tick(60)  # 60 kadri sekundē (FPS)

pygame.mixer.music.stop()
pygame.quit()
