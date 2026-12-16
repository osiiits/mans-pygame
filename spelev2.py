import pygame
import random

pygame.init()

# --- 1. IESTATĪJUMI ---
PLATUMS, AUGSTUMS = 800, 600
TEKSTA_KRASA = (255, 255, 255)
UZVARAS_KRASA = (255, 215, 0)
ATRUMS = 5
SPARNU_IESPEJA, SPARNU_ILGUMS = 0.30, 5000
LEDUS_IESPEJA, LEDUS_ILGUMS = 0.30, 3000

pygame.mixer.music.load("muzika.wav")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

# --- 2. LOGS, FONTI UN BILDES ---
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Monētu vācējs v0.1")
pulkstenis = pygame.time.Clock()
fonts = pygame.font.Font("Minecraft.ttf", 24)
mazais_fonts = pygame.font.Font("Minecraft.ttf", 16)

def ieladet_bildi(fails, izm):
    return pygame.transform.scale(pygame.image.load(fails), izm)

def nejausa_pozicija(plat, augst):
    return random.randint(20, PLATUMS - plat), random.randint(50, AUGSTUMS - augst)

bilde_fons = ieladet_bildi("back.png", (PLATUMS, AUGSTUMS))
bilde_speletajs = ieladet_bildi("maiss.png", (70, 70))
bilde_moneta = ieladet_bildi("moneta.png", (70, 130))
bilde_skerslis = ieladet_bildi("skerslis.png", (50, 50))
bilde_sparni = ieladet_bildi("sparni.png", (45, 110))
bilde_ledus = ieladet_bildi("ledus.png", (60, 60))

# --- 3. OBJEKTI ---
speletajs = pygame.Rect(280, 180, 40, 40)
moneta = pygame.Rect(*nejausa_pozicija(45, 45), 50, 30)

# Katrs elements: [taisnstūris, dx, dy]
skersli = [
    [pygame.Rect(*nejausa_pozicija(65, 65), 50, 50), 3, 2],
    [pygame.Rect(*nejausa_pozicija(65, 65), 50, 50), -3, 2],
]

sparnu_bonuss = pygame.Rect(*nejausa_pozicija(65, 65), 45, 45)
sparni_redzami = random.random() < SPARNU_IESPEJA
sparnu_beigas_laiks = 0

ledus_bonuss = pygame.Rect(*nejausa_pozicija(65, 65), 40, 40)
ledus_redzams = random.random() < LEDUS_IESPEJA
ledus_beigas_laiks = 0

punkti = 0
norade = mazais_fonts.render("controls - arrows or WASD | Goal - 10p", True, (200, 200, 200))

def atstatit_skerslus(dx1=3, dy1=2, dx2=-3, dy2=2):
    skersli[0][1], skersli[0][2] = dx1, dy1
    skersli[1][1], skersli[1][2] = dx2, dy2

def parvietot_skerslus():
    for s in skersli:
        s[0].x += s[1]
        s[0].y += s[2]

# --- 4. GALVENAIS CIKLS ---
darbojas = True
while darbojas:
    laiks = pygame.time.get_ticks()
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    taustini = pygame.key.get_pressed()

    # Bonusu laika beigas (ja nav uzvarēts)
    if punkti < 10:
        if sparnu_beigas_laiks and laiks >= sparnu_beigas_laiks:
            ATRUMS = 5
            sparnu_beigas_laiks = 0
        if ledus_beigas_laiks and laiks >= ledus_beigas_laiks:
            atstatit_skerslus()
            ledus_beigas_laiks = 0

    # Spēlētāja kustība
    if (taustini[pygame.K_LEFT] or taustini[pygame.K_a]) and speletajs.left > 0:
        speletajs.x -= ATRUMS
    if (taustini[pygame.K_RIGHT] or taustini[pygame.K_d]) and speletajs.right < PLATUMS:
        speletajs.x += ATRUMS
    if (taustini[pygame.K_UP] or taustini[pygame.K_w]) and speletajs.top > 0:
        speletajs.y -= ATRUMS
    if (taustini[pygame.K_DOWN] or taustini[pygame.K_s]) and speletajs.bottom < AUGSTUMS:
        speletajs.y += ATRUMS

    # Šķēršļu kustība un atsišanās no malām
    for s in skersli:
        rect, dx, dy = s
        rect.x += dx
        rect.y += dy
        if rect.left <= 0 or rect.right >= PLATUMS:
            s[1] = -dx
        if rect.top <= 0 or rect.bottom >= AUGSTUMS:
            s[2] = -dy

    # Bonusu parādīšanās un sadursmes
    if not sparni_redzami and random.random() < SPARNU_IESPEJA:
        sparnu_bonuss.topleft = nejausa_pozicija(65, 65)
        sparni_redzami = True
    if not ledus_redzams and random.random() < LEDUS_IESPEJA:
        ledus_bonuss.topleft = nejausa_pozicija(65, 65)
        ledus_redzams = True

    if sparni_redzami and speletajs.colliderect(sparnu_bonuss):
        ATRUMS *= 1.5
        sparnu_beigas_laiks = laiks + SPARNU_ILGUMS
        sparni_redzami = False

    if ledus_redzams and speletajs.colliderect(ledus_bonuss):
        atstatit_skerslus(0, 0, 0, 0)
        ledus_beigas_laiks = laiks + LEDUS_ILGUMS
        ledus_redzams = False

    # Monētas savākšana
    if speletajs.colliderect(moneta):
        punkti += 1
        moneta.topleft = nejausa_pozicija(45, 45)
        for s in skersli:
            s[0].topleft = nejausa_pozicija(65, 65)

    # Zīmēšana
    ekrans.blit(bilde_fons, (0, 0))

    # Sadursme ar šķēršļiem
    for s in skersli:
        if speletajs.colliderect(s[0]) and punkti > 0:
            punkti -= 1
            for item in skersli:
                item[0].topleft = nejausa_pozicija(65, 65)
            break

    for s in skersli:
        ekrans.blit(bilde_skerslis, s[0])
    ekrans.blit(bilde_moneta, moneta)
    if sparni_redzami:
        ekrans.blit(bilde_sparni, sparnu_bonuss)
    if ledus_redzams:
        ekrans.blit(bilde_ledus, ledus_bonuss)
    ekrans.blit(bilde_speletajs, speletajs)

    ekrans.blit(fonts.render(f"Points: {punkti}", True, TEKSTA_KRASA), (15, 12))
    ekrans.blit(norade, (15, AUGSTUMS - 30))

    if sparnu_beigas_laiks > laiks and punkti < 10:
        sek = (sparnu_beigas_laiks - laiks) / 1000
        ekrans.blit(mazais_fonts.render(f"Speed 1.5x: {sek:.1f}s", True, TEKSTA_KRASA), (15, 42))

    if ledus_beigas_laiks > laiks and punkti < 10:
        sek = (ledus_beigas_laiks - laiks) / 1000
        ekrans.blit(mazais_fonts.render(f"Bricks frozen: {sek:.1f}s", True, TEKSTA_KRASA), (15, 58))

    # Uzvara
    if punkti >= 10:
        atstatit_skerslus(0, 0, 0, 0)
        ATRUMS = 0

        ekrans.blit(fonts.render("YOU WIN!", True, UZVARAS_KRASA), (PLATUMS // 2 - 60, AUGSTUMS // 2 - 45))
        ekrans.blit(fonts.render("PRESS ESC TO EXIT", True, UZVARAS_KRASA), (PLATUMS // 2 - 130, AUGSTUMS // 2 + 5))
        ekrans.blit(fonts.render("OR PRESS SPACE TO TRY AGAIN", True, UZVARAS_KRASA), (PLATUMS // 2 - 220, AUGSTUMS // 2 + 40))

        if taustini[pygame.K_SPACE]:
            punkti = 0
            ATRUMS = 5
            speletajs.topleft = (280, 180)
            moneta.topleft = nejausa_pozicija(45, 45)
            for s in skersli:
                s[0].topleft = nejausa_pozicija(65, 65)
            atstatit_skerslus()

        if taustini[pygame.K_ESCAPE]:
            darbojas = False

    pygame.display.flip()
    pulkstenis.tick(60)

pygame.mixer.music.stop()
pygame.quit()