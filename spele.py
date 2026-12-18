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
TEKSTA_KRASA = (255, 255, 255)   # Balts teksts
UZVARAS_KRASA = (255, 215, 0)    # Uzvaras krāsa
ATRUMS = 5                       # Spēlētāja kustības ātrums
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
lielais_fonts = pygame.font.Font("Minecraft.ttf", 48)

# Fona bilde
bilde_fons = pygame.image.load("back.png")
bilde_fons = pygame.transform.scale(bilde_fons, (PLATUMS, AUGSTUMS))
# spēlētāja bilde
bilde_speletajs = pygame.image.load("maiss.png")
bilde_speletajs = pygame.transform.scale(bilde_speletajs, (70, 70))
# monētas bilde 
bilde_moneta = pygame.image.load("moneta.png")
bilde_moneta = pygame.transform.scale(bilde_moneta, (70, 130))
# sķērslis bilde
bilde_skerslis = pygame.image.load("skerslis.png")
bilde_skerslis = pygame.transform.scale(bilde_skerslis, (50, 50))
# spārnu bilde
bilde_sparni = pygame.image.load("sparni.png")
bilde_sparni = pygame.transform.scale(bilde_sparni, (45, 110))
# Ledus bilde
bilde_ledus = pygame.image.load("ledus.png")
bilde_ledus = pygame.transform.scale(bilde_ledus, (60, 60))
# sirds bilde
bilde_sirds = pygame.image.load("sirds.png")
bilde_sirds = pygame.transform.scale(bilde_sirds, (80, 80))

# Spēlētājs, sķērslis un monēta kā taisnstūri: (x, y, platums, augstums)
speletajs = pygame.Rect(280, 180, 40, 40)
moneta = pygame.Rect(random.randint(20, PLATUMS - 45), random.randint(50, AUGSTUMS - 45), 40, 40)
skerslis = pygame.Rect(random.randint(20, PLATUMS - 65), random.randint(50, AUGSTUMS - 65), 40, 40)
skerslis1 = pygame.Rect(random.randint(20, PLATUMS - 65), random.randint(50, AUGSTUMS - 65), 40, 40)

sparnu_bonuss = pygame.Rect(random.randint(20, PLATUMS - 65), random.randint(50, AUGSTUMS - 65), 40, 40)
sparni_redzami = random.random() < SPARNU_IESPEJA  # sākotnējā 30% pārbaude
sparnu_beigas_laiks = 0

ledus_bonuss = pygame.Rect(random.randint(20, PLATUMS - 65), random.randint(50, AUGSTUMS - 65), 40, 40)
ledus_redzams = random.random() < LEDUS_IESPEJA  # sākotnējā 30% pārbaude
ledus_beigas_laiks = 0

# ŠĶĒRŠĻU kustības ātrumi
skerslis_x = 3
skerslis_y = 2

skerslis1_x = -3
skerslis1_y = 2

punkti = 0
dzivibas = 3
spele_sakta = False
spele_pauzeta = False

# --- 3. GALVENAIS SPĒLES CIKLS ---
darbojas = True
while darbojas:
    pasreizejais_laiks = pygame.time.get_ticks()  # pašreizējais laiks (ms)

    # A) Notikumu pārbaude (loga aizvēršana)
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    taustini = pygame.key.get_pressed()  # nolasām taustiņus cikla sākumā

    if not spele_sakta:
            ekrans.blit(bilde_fons, (0, 0))
    
            # Puscaurspīdīgs tumšs slānis, lai teksts labāk izceltos
            overlay = pygame.Surface((PLATUMS, AUGSTUMS), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            ekrans.blit(overlay, (0, 0))

            virsraksts = lielais_fonts.render("MONETU VACEJS", True, UZVARAS_KRASA)
            apraksts = mazais_fonts.render("GET 10 COINS!", True, TEKSTA_KRASA)
            vadiba = mazais_fonts.render("MOVEMENT: ARROW KEYS OR WASD", True, (200, 200, 200))
            sakt_teksts = fonts.render("PRESS ENTER TO START", True, UZVARAS_KRASA)
            iziet_teksts = mazais_fonts.render("PRESS ESC TO QUIT", True, (200, 200, 200))
  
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
       
    # Pārbauda, vai 5 sekunžu bonuss nav beidzies (ja spēle nav uzvarēta)
    if punkti < 10:
        if sparnu_beigas_laiks > 0 and pasreizejais_laiks >= sparnu_beigas_laiks:
            ATRUMS = 5
            sparnu_beigas_laiks = 0
    if punkti < 10:
            if ledus_beigas_laiks > 0 and pasreizejais_laiks >= ledus_beigas_laiks:
                skerslis_x = 3
                skerslis_y = 2
                skerslis1_x = -3
                skerslis1_y = 2
                ledus_beigas_laiks = 0

    # B) Spēlētāja kustība ar bultiņām un WASD(un loga robežu pārbaude)
    if (taustini[pygame.K_LEFT] or taustini[pygame.K_a]) and speletajs.left > 0:
        speletajs.x -= ATRUMS
    if (taustini[pygame.K_RIGHT] or taustini[pygame.K_d]) and speletajs.right < PLATUMS:
        speletajs.x += ATRUMS
    if (taustini[pygame.K_UP] or taustini[pygame.K_w]) and speletajs.top > 0:
        speletajs.y -= ATRUMS
    if (taustini[pygame.K_DOWN] or taustini[pygame.K_s]) and speletajs.bottom < AUGSTUMS:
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

    # ja bonuss nav uz ekrāna, ar 30% iespēju tas parādās jaunā vietā
        if not sparni_redzami and random.random() < SPARNU_IESPEJA:
            sparnu_bonuss.x = random.randint(20, PLATUMS - 65)
            sparnu_bonuss.y = random.randint(50, AUGSTUMS - 65)
            sparni_redzami = True

        if not ledus_redzams and random.random() < LEDUS_IESPEJA:
            ledus_bonuss.x = random.randint(20, PLATUMS - 65)
            ledus_bonuss.y = random.randint(50, AUGSTUMS - 65)
            ledus_redzams = True

    # sadursme darbojas tikai tad, ja bonuss ir redzams
    if sparni_redzami and speletajs.colliderect(sparnu_bonuss):
        ATRUMS *= 1.5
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
        
    # D) Zīmēšana uz ekrāna
    norade = mazais_fonts.render("controls - arrows or WASD | Goal - 10p", True, (200, 200, 200))
    ekrans.blit(bilde_fons, (0, 0))

    # Bonuss - šķērslis
    if speletajs.colliderect(skerslis):
        dzivibas -= 1
        skerslis.x = random.randint(20, PLATUMS - 65)
        skerslis.y = random.randint(50, AUGSTUMS - 65)

        skerslis1.x = random.randint(20, PLATUMS - 65)
        skerslis1.y = random.randint(50, AUGSTUMS - 65)
    elif speletajs.colliderect(skerslis1):
        dzivibas -= 1
        skerslis.x = random.randint(20, PLATUMS - 65)
        skerslis.y = random.randint(50, AUGSTUMS - 65)
        
        skerslis1.x = random.randint(20, PLATUMS - 65)
        skerslis1.y = random.randint(50, AUGSTUMS - 65)

    # ŠĶērsli
    ekrans.blit(bilde_skerslis, skerslis)
    ekrans.blit(bilde_skerslis, skerslis1)
    # Monēta
    ekrans.blit(bilde_moneta, moneta)
    # bonuss tiek zīmēts tikai tad, ja bonuss_redzams ir True
    if sparni_redzami:
        ekrans.blit(bilde_sparni, sparnu_bonuss)
    if ledus_redzams:
        ekrans.blit(bilde_ledus, ledus_bonuss)
    # Spēlētājs 
    ekrans.blit(bilde_speletajs, speletajs)
    # dzīvības
    if dzivibas == 3:
        ekrans.blit(bilde_sirds, (220, -15))
        ekrans.blit(bilde_sirds, (260, -15))
        ekrans.blit(bilde_sirds, (300, -15))
    elif dzivibas == 2:
        ekrans.blit(bilde_sirds, (220, -15))
        ekrans.blit(bilde_sirds, (260, -15))
    elif dzivibas == 1:
        ekrans.blit(bilde_sirds, (220, -15))
    else:
        # Puscaurspīdīgs tumšs slānis, lai teksts labāk izceltos
        overlay = pygame.Surface((PLATUMS, AUGSTUMS), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        ekrans.blit(overlay, (0, 0))

        skerslis_x = 0
        skerslis_y = 0
        skerslis1_x = 0
        skerslis1_y = 0
        ATRUMS = 0

        zaudeji = lielais_fonts.render("YOU LOSE!", True, (255, 0, 0))
        ekrans.blit(zaudeji, (PLATUMS // 2 - zaudeji.get_width() // 2, AUGSTUMS // 2 - 50))

        meginat = fonts.render("PRESS SPACE TO TRY AGAIN", True, (255, 0, 0))
        ekrans.blit(meginat, (PLATUMS // 2 - meginat.get_width() // 2, AUGSTUMS // 2 + 40))
        # sākšana no jauna
        if taustini[pygame.K_SPACE]:
            dzivibas = 3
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
            ATRUMS = 5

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

    if taustini[pygame.K_ESCAPE]:
        spele_pauzeta = True
    if punkti < 10 and dzivibas > 0:
        if spele_pauzeta:
            overlay = pygame.Surface((PLATUMS, AUGSTUMS), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            ekrans.blit(overlay, (0, 0))

            pauze = lielais_fonts.render("GAME PAUSED", True, TEKSTA_KRASA)
            ekrans.blit(pauze, (PLATUMS // 2 - pauze.get_width() // 2, 75))
            atsakt = fonts.render("PRESS ENTER OR SPACE TO RESUME", True, TEKSTA_KRASA)
            ekrans.blit(atsakt, (PLATUMS // 2 - atsakt.get_width() // 2, 125))

            skerslis_x = 0
            skerslis_y = 0
            skerslis1_x = 0
            skerslis1_y = 0
            ATRUMS = 0
            if taustini[pygame.K_RETURN] or taustini[pygame.K_SPACE]:
                spele_pauzeta = False
                skerslis_x = 3
                skerslis_y = 2
                skerslis1_x = -3
                skerslis1_y = 2
                ATRUMS = 5

    # Uzvaras paziņojums
    if punkti >= 10:
        skerslis_x = 0
        skerslis_y = 0
        skerslis1_x = 0
        skerslis1_y = 0
        ATRUMS = 0

        # Puscaurspīdīgs tumšs slānis, lai teksts labāk izceltos
        overlay = pygame.Surface((PLATUMS, AUGSTUMS), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        ekrans.blit(overlay, (0, 0))
        

        uzvara = lielais_fonts.render("YOU WIN!", True, UZVARAS_KRASA)
        ekrans.blit(uzvara, (PLATUMS // 2 - uzvara.get_width() // 2, AUGSTUMS // 2 - 50))

        meginat = fonts.render(" OR PRESS SPACE TO TRY AGAIN", True, TEKSTA_KRASA)
        ekrans.blit(meginat, (PLATUMS // 2 - meginat.get_width() // 2, AUGSTUMS // 2 + 40))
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
            ATRUMS = 5
            dzivibas = 3

        # iziešana no spēles
        iziet = fonts.render("PRESS ESC TO EXIT", True, TEKSTA_KRASA)
        ekrans.blit(iziet, (PLATUMS // 2 - iziet.get_width() // 2, AUGSTUMS // 2 + 5))
        if taustini[pygame.K_ESCAPE]:
            darbojas = False
        
    pygame.display.flip()
    pulkstenis.tick(60)  # 60 kadri sekundē (FPS)

pygame.mixer.music.stop()
pygame.quit()
