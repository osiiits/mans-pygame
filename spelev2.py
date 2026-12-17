# ==============================================================================
# MONĒTU VĀCĒJS v0.1 (Sākuma spēle 10. klasei ar Pygame)
# ==============================================================================
# Pirms palaišanas terminālī uzinstalē pygame:
#     python -m pip install pygame
# Vadība: bultiņu taustiņi (← ↑ ↓ →) vai WASD. Mērķis: savākt 10 monētas!
# ==============================================================================

import pygame
import random

pygame.init()

# --- 1. IESTATĪJUMI (DROŠI MAINI ŠĪS VĒRTĪBAS!) ---
PLATUMS = 600
AUGSTUMS = 400
TEKSTA_KRASA = (255, 255, 255)   # Balts teksts
UZVARAS_KRASA = (255, 215, 0)    # Uzvaras krāsa
SAKOTNEJAIS_ATRUMS = 5           # Spēlētāja pamata ātrums
ATRUMS = SAKOTNEJAIS_ATRUMS
SPARNU_IESPEJA = 0.30            # 30% iespēja, ka parādīsies
SPARNU_ILGUMS = 5000             # 5 sekundes (5000 milisekundes)
LEDUS_IESPEJA = 0.30             # 30% iespēja, ka parādīsies
LEDUS_ILGUMS = 3000              # 3 sekundes (3000 milisekundes)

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
# Monētas bilde
bilde_moneta = pygame.image.load("moneta.png")
bilde_moneta = pygame.transform.scale(bilde_moneta, (70, 130))
# Šķēršļa bilde
bilde_skerslis = pygame.image.load("skerslis.png")
bilde_skerslis = pygame.transform.scale(bilde_skerslis, (50, 50))
# Spārnu bilde
bilde_sparni = pygame.image.load("sparni.png")
bilde_sparni = pygame.transform.scale(bilde_sparni, (45, 110))
# Ledus bilde
bilde_ledus = pygame.image.load("ledus.png")
bilde_ledus = pygame.transform.scale(bilde_ledus, (60, 60))

# Spēlētājs, šķēršļi un monēta kā taisnstūri: (x, y, platums, augstums)
speletajs = pygame.Rect(280, 180, 40, 40)
moneta = pygame.Rect(random.randint(20, PLATUMS - 45), random.randint(50, AUGSTUMS - 45), 40, 40)
skerslis = pygame.Rect(random.randint(20, PLATUMS - 65), random.randint(50, AUGSTUMS - 65), 40, 40)
skerslis1 = pygame.Rect(random.randint(20, PLATUMS - 65), random.randint(50, AUGSTUMS - 65), 40, 40)

sparnu_bonuss = pygame.Rect(random.randint(20, PLATUMS - 65), random.randint(50, AUGSTUMS - 65), 40, 40)
sparni_redzami = random.random() < SPARNU_IESPEJA
sparnu_beigas_laiks = 0

ledus_bonuss = pygame.Rect(random.randint(20, PLATUMS - 65), random.randint(50, AUGSTUMS - 65), 40, 40)
ledus_redzams = random.random() < LEDUS_IESPEJA
ledus_beigas_laiks = 0

# ŠĶĒRŠĻU kustības ātrumi
skerslis_x = 3
skerslis_y = 2

skerslis1_x = -3
skerslis1_y = 2

punkti = 0
spele_sakta = False

# --- 3. GALVENAIS SPĒLES CIKLS ---
darbojas = True
while darbojas:
    pasreizejais_laiks = pygame.time.get_ticks()  # Pašreizējais laiks (ms)

    # A) Notikumu pārbaude (loga aizvēršana)
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    taustini = pygame.key.get_pressed()

    # ==========================================================================
    # SĀKUMA IZVĒLNE (MENU SCREEN)
    # ==========================================================================
    if not spele_sakta:
        ekrans.blit(bilde_fons, (0, 0))

        # Puscaurspīdīgs tumšs slānis, lai teksts labāk izceltos
        overlay = pygame.Surface((PLATUMS, AUGSTUMS), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        ekrans.blit(overlay, (0, 0))

        virsraksts = fonts.render("MONETU VACEJS", True, UZVARAS_KRASA)
        apraksts = mazais_fonts.render("Savac 10 monetas un izvairies no skersliem!", True, TEKSTA_KRASA)
        vadiba = mazais_fonts.render("Kustiba: Bultinas vai WASD", True, (200, 200, 200))
        sakt_teksts = fonts.render("SPIED ENTER, LAI SAKT", True, UZVARAS_KRASA)
        iziet_teksts = mazais_fonts.render("SPIED ESC, LAI IZIETU", True, (200, 200, 200))

        ekrans.blit(virsraksts, (PLATUMS // 2 - virsraksts.get_width() // 2, 75))
        ekrans.blit(apraksts, (PLATUMS // 2 - apraksts.get_width() // 2, 125))
        ekrans.blit(vadiba, (PLATUMS // 2 - vadiba.get_width() // 2, 155))
        ekrans.blit(sakt_teksts, (PLATUMS // 2 - sakt_teksts.get_width() // 2, 225))
        ekrans.blit(iziet_teksts, (PLATUMS // 2 - iziet_teksts.get_width() // 2, 270))

        if taustini[pygame.K_RETURN] or taustini[pygame.K_SPACE]:
            spele_sakta = True
            pygame.time.delay(150)  # Neliela pauze, lai uzreiz nenostrādātu restartēšana
        if taustini[pygame.K_ESCAPE]:
            darbojas = False

        pygame.display.flip()
        pulkstenis.tick(60)
        continue  # Izlaid pārējo spēles ciklu, kamēr esam izvēlnē

    # ==========================================================================
    # PAŠA SPĒLE
    # ==========================================================================

    # Pārbauda, vai bonusu laiks nav beidzies (ja spēle nav uzvarēta)
    if punkti < 10:
        if sparnu_beigas_laiks > 0 and pasreizejais_laiks >= sparnu_beigas_laiks:
            ATRUMS = SAKOTNEJAIS_ATRUMS
            sparnu_beigas_laiks = 0

        if ledus_beigas_laiks > 0 and pasreizejais_laiks >= ledus_beigas_laiks:
            skerslis_x = 3 if skerslis_x >= 0 else -3
            skerslis_y = 2 if skerslis_y >= 0 else -2
            skerslis1_x = -3 if skerslis1_x <= 0 else 3
            skerslis1_y = 2 if skerslis1_y >= 0 else -2
            ledus_beigas_laiks = 0

    # B) Spēlētāja kustība ar bultiņām un WASD (un loga robežu pārbaude)
    if (taustini[pygame.K_LEFT] or taustini[pygame.K_a]) and speletajs.left > 0:
        speletajs.x -= ATRUMS
    if (taustini[pygame.K_RIGHT] or taustini[pygame.K_d]) and speletajs.right < PLATUMS:
        speletajs.x += ATRUMS
    if (taustini[pygame.K_UP] or taustini[pygame.K_w]) and speletajs.top > 0:
        speletajs.y -= ATRUMS
    if (taustini[pygame.K_DOWN] or taustini[pygame.K_s]) and speletajs.bottom < AUGSTUMS:
        speletajs.y += ATRUMS

    # Šķēršļu kustība
    skerslis.x += skerslis_x
    skerslis.y += skerslis_y
    if skerslis.left <= 0 or skerslis.right >= PLATUMS:
        skerslis_x = -skerslis_x
    if skerslis.top <= 0 or skerslis.bottom >= AUGSTUMS:
        skerslis_y = -skerslis_y

    skerslis1.x += skerslis1_x
    skerslis1.y += skerslis1_y
    if skerslis1.left <= 0 or skerslis1.right >= PLATUMS:
        skerslis1_x = -skerslis1_x
    if skerslis1.top <= 0 or skerslis1.bottom >= AUGSTUMS:
        skerslis1_y = -skerslis1_y

    # Ja bonuss nav uz ekrāna, ar noteiktu iespēju tas parādās jaunā vietā
    if not sparni_redzami and random.random() < SPARNU_IESPEJA * 0.05:
        sparnu_bonuss.x = random.randint(20, PLATUMS - 65)
        sparnu_bonuss.y = random.randint(50, AUGSTUMS - 65)
        sparni_redzami = True

    if not ledus_redzams and random.random() < LEDUS_IESPEJA * 0.05:
        ledus_bonuss.x = random.randint(20, PLATUMS - 65)
        ledus_bonuss.y = random.randint(50, AUGSTUMS - 65)
        ledus_redzams = True

    # Sadursme ar bonusiem darbojas tikai tad, ja bonuss ir redzams
    if sparni_redzami and speletajs.colliderect(sparnu_bonuss):
        ATRUMS = SAKOTNEJAIS_ATRUMS * 1.5
        sparnu_beigas_laiks = pasreizejais_laiks + SPARNU_ILGUMS
        sparni_redzami = False

    if ledus_redzams and speletajs.colliderect(ledus_bonuss):
        skerslis_x = 0
        skerslis_y = 0
        skerslis1_x = 0
        skerslis1_y = 0
        ledus_beigas_laiks = pasreizejais_laiks + LEDUS_ILGUMS
        ledus_redzams = False

    # C) Sadursmes pārbaude: vai spēlētājs pieskārās monētai?
    if speletajs.colliderect(moneta):
        punkti += 1
        moneta.x = random.randint(20, PLATUMS - 45)
        moneta.y = random.randint(50, AUGSTUMS - 45)

        skerslis.x = random.randint(20, PLATUMS - 65)
        skerslis.y = random.randint(50, AUGSTUMS - 65)
        skerslis1.x = random.randint(20, PLATUMS - 65)
        skerslis1.y = random.randint(50, AUGSTUMS - 65)

    # D) Zīmēšana uz ekrāna
    norade = mazais_fonts.render("controls - arrows or WASD | Goal - 10p", True, (200, 200, 200))
    ekrans.blit(bilde_fons, (0, 0))

    # Sadursme ar šķēršļiem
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

    # Šķēršļi
    ekrans.blit(bilde_skerslis, skerslis)
    ekrans.blit(bilde_skerslis, skerslis1)
    # Monēta
    ekrans.blit(bilde_moneta, moneta)
    # Bonusi
    if sparni_redzami:
        ekrans.blit(bilde_sparni, sparnu_bonuss)
    if ledus_redzams:
        ekrans.blit(bilde_ledus, ledus_bonuss)
    # Spēlētājs
    ekrans.blit(bilde_speletajs, speletajs)

    teksts = fonts.render(f"Points: {punkti}", True, TEKSTA_KRASA)
    ekrans.blit(teksts, (15, 12))
    ekrans.blit(norade, (15, AUGSTUMS - 30))

    # Ekrānā parāda atlikušās sekundes, kamēr bonuss aktīvs
    if sparnu_beigas_laiks > pasreizejais_laiks and punkti < 10:
        atlikusas_sekundes = (sparnu_beigas_laiks - pasreizejais_laiks) / 1000
        sparnu_teksts = mazais_fonts.render(f"Speed 1.5x: {atlikusas_sekundes:.1f}s", True, TEKSTA_KRASA)
        ekrans.blit(sparnu_teksts, (15, 42))

    if ledus_beigas_laiks > pasreizejais_laiks and punkti < 10:
        atlikusas_sekundes = (ledus_beigas_laiks - pasreizejais_laiks) / 1000
        ledus_teksts = mazais_fonts.render(f"Bricks frozen: {atlikusas_sekundes:.1f}s", True, TEKSTA_KRASA)
        ekrans.blit(ledus_teksts, (15, 58))

    # Uzvaras paziņojums
    if punkti >= 10:
        skerslis_x = 0
        skerslis_y = 0
        skerslis1_x = 0
        skerslis1_y = 0
        ATRUMS = 0
        sparnu_beigas_laiks = 0
        ledus_beigas_laiks = 0

        uzvara = fonts.render("YOU WIN!", True, UZVARAS_KRASA)
        ekrans.blit(uzvara, (PLATUMS // 2 - 60, AUGSTUMS // 2 - 45))

        meginat = fonts.render("OR PRESS SPACE TO TRY AGAIN", True, UZVARAS_KRASA)
        ekrans.blit(meginat, (PLATUMS // 2 - 220, AUGSTUMS // 2 + 40))

        # Sākšana no jauna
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
            ATRUMS = SAKOTNEJAIS_ATRUMS

        # Izzišana / atgriešanās izvēlnē vai iziešana
        iziet = fonts.render("PRESS ESC TO EXIT", True, UZVARAS_KRASA)
        ekrans.blit(iziet, (PLATUMS // 2 - 130, AUGSTUMS // 2 + 5))
        if taustini[pygame.K_ESCAPE]:
            darbojas = False

    pygame.display.flip()
    pulkstenis.tick(60)  # 60 kadri sekundē (FPS)

pygame.mixer.music.stop()
pygame.quit()