# ==============================================================================
# MONĒTU VĀCĒJS v0.2 (Sākuma spēle 10. klasei ar Pygame)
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
PAMATA_ATRUMS = 5                # Spēlētāja pamata kustības ātrums
SPARNU_IESPEJA = 0.30            # 30% iespēja, ka parādīsies
SPARNU_ILGUMS = 5000             # 5 sekundes (5000 milisekundes)
LEDUS_IESPEJA = 0.30             # 30% iespēja, ka parādīsies
LEDUS_ILGUMS = 3000              # 3 sekundes (3000 milisekundes)
UZVARAS_PUNKTI = 10              # Nepieciešamais punktu skaits uzvarai

# Fona mūzikas ielāde un palaišana bezgalīgā ciklā (-1)
pygame.mixer.music.load("muzika.wav")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

# --- 2. LOGA UN OBJEKTU IZVEIDE ---
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Monētu vācējs v0.2")
pulkstenis = pygame.time.Clock()
fonts = pygame.font.Font("Minecraft.ttf", 24)
mazais_fonts = pygame.font.Font("Minecraft.ttf", 16)

# Attēlu ielāde un mērogošana
bilde_fons = pygame.transform.scale(pygame.image.load("back.png"), (PLATUMS, AUGSTUMS))
bilde_speletajs = pygame.transform.scale(pygame.image.load("maiss.png"), (70, 70))
bilde_moneta = pygame.transform.scale(pygame.image.load("moneta.png"), (70, 130))
bilde_skerslis = pygame.transform.scale(pygame.image.load("skerslis.png"), (50, 50))
bilde_sparni = pygame.transform.scale(pygame.image.load("sparni.png"), (45, 110))
bilde_ledus = pygame.transform.scale(pygame.image.load("ledus.png"), (60, 60))
bilde_sirds = pygame.transform.scale(pygame.image.load("sirds.png"), (80, 80))

# Taisnstūri (hitboxi)
speletajs = pygame.Rect(280, 180, 40, 40)
moneta = pygame.Rect(0, 0, 40, 40)

# Šķēršļu saraksts (katrs elements ir vārdnīca ar taisnstūri un ātrumiem)
skersli = [
    {"rect": pygame.Rect(0, 0, 40, 40), "vx": 3, "vy": 2},
    {"rect": pygame.Rect(0, 0, 40, 40), "vx": -3, "vy": 2},
]

sparnu_bonuss = pygame.Rect(0, 0, 40, 40)
sparni_redzami = False
sparnu_beigas_laiks = 0

ledus_bonuss = pygame.Rect(0, 0, 40, 40)
ledus_redzams = False
ledus_beigas_laiks = 0

punkti = 0
dzivibas = 3
speletajs_atrums = PAMATA_ATRUMS
spele_sakta = False
spele_pauzeta = False


def nejausa_pozicija(objekts, min_y=50, atstarpe_x=45, atstarpe_y=45):
    """Pārvieto taisnstūri uz nejaušām koordinātēm ekrāna robežās."""
    objekts.x = random.randint(20, PLATUMS - atstarpe_x)
    objekts.y = random.randint(min_y, AUGSTUMS - atstarpe_y)


def atiestatit_skerslus():
    """Atiestata visu šķēršļu atrašanās vietas un sākuma ātrumus."""
    for indekss, sk in enumerate(skersli):
        nejausa_pozicija(sk["rect"], min_y=50, atstarpe_x=65, atstarpe_y=65)
        sk["vx"] = 3 if indekss % 2 == 0 else -3
        sk["vy"] = 2


def atiestatit_speli():
    """Atiestata spēles stāvokli uz sākuma vērtībām."""
    global punkti, dzivibas, speletajs_atrums
    global sparni_redzami, sparnu_beigas_laiks
    global ledus_redzams, ledus_beigas_laiks, spele_pauzeta

    punkti = 0
    dzivibas = 3
    speletajs_atrums = PAMATA_ATRUMS
    sparni_redzami = False
    sparnu_beigas_laiks = 0
    ledus_redzams = False
    ledus_beigas_laiks = 0
    spele_pauzeta = False

    speletajs.x = 280
    speletajs.y = 180
    nejausa_pozicija(moneta, min_y=50, atstarpe_x=45, atstarpe_y=45)
    atiestatit_skerslus()


# Sākotnējā objektu novietošana
atiestatit_speli()
sparni_redzami = random.random() < SPARNU_IESPEJA
if sparni_redzami:
    nejausa_pozicija(sparnu_bonuss, min_y=50, atstarpe_x=65, atstarpe_y=65)

ledus_redzams = random.random() < LEDUS_IESPEJA
if ledus_redzams:
    nejausa_pozicija(ledus_bonuss, min_y=50, atstarpe_x=65, atstarpe_y=65)

# --- 3. GALVENAIS SPĒLES CIKLS ---
darbojas = True
while darbojas:
    pasreizejais_laiks = pygame.time.get_ticks()

    # A) Notikumu pārbaude
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False
        if notikums.type == pygame.KEYDOWN and notikums.key == pygame.K_ESCAPE:
            pass

    taustini = pygame.key.get_pressed()

    # Sākuma izvēlne
    if not spele_sakta:
        ekrans.blit(bilde_fons, (0, 0))

        overlay = pygame.Surface((PLATUMS, AUGSTUMS), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        ekrans.blit(overlay, (0, 0))

        virsraksts = fonts.render("MONETU VACEJS", True, UZVARAS_KRASA)
        apraksts = mazais_fonts.render(f"GET {UZVARAS_PUNKTI} COINS!", True, TEKSTA_KRASA)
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
            pygame.time.delay(150)
        if taustini[pygame.K_ESCAPE]:
            darbojas = False

        pygame.display.flip()
        pulkstenis.tick(60)
        continue

    spele_aktiva = dzivibas > 0 and punkti < UZVARAS_PUNKTI and not spele_pauzeta

    if spele_aktiva:
        # Pārbauda, vai beidzies spārnu bonuss
        if sparnu_beigas_laiks > 0 and pasreizejais_laiks >= sparnu_beigas_laiks:
            speletajs_atrums = PAMATA_ATRUMS
            sparnu_beigas_laiks = 0

        # Pārbauda, vai beidzies ledus bonuss
        if ledus_beigas_laiks > 0 and pasreizejais_laiks >= ledus_beigas_laiks:
            for indekss, sk in enumerate(skersli):
                sk["vx"] = 3 if indekss % 2 == 0 else -3
                sk["vy"] = 2
            ledus_beigas_laiks = 0

        # B) Spēlētāja kustība
        if (taustini[pygame.K_LEFT] or taustini[pygame.K_a]) and speletajs.left > 0:
            speletajs.x -= speletajs_atrums
        if (taustini[pygame.K_RIGHT] or taustini[pygame.K_d]) and speletajs.right < PLATUMS:
            speletajs.x += speletajs_atrums
        if (taustini[pygame.K_UP] or taustini[pygame.K_w]) and speletajs.top > 0:
            speletajs.y -= speletajs_atrums
        if (taustini[pygame.K_DOWN] or taustini[pygame.K_s]) and speletajs.bottom < AUGSTUMS:
            speletajs.y += speletajs_atrums

        # Šķēršļu kustība un atlekšana no malām ciklā
        for sk in skersli:
            rect = sk["rect"]
            rect.x += sk["vx"]
            rect.y += sk["vy"]
            if rect.left <= 0 or rect.right >= PLATUMS:
                sk["vx"] = -sk["vx"]
            if rect.top <= 0 or rect.bottom >= AUGSTUMS:
                sk["vy"] = -sk["vy"]

        # Bonusu nejauša parādīšanās (pareizā atkāpē galvenajā ciklā)
        if not sparni_redzami and random.random() < SPARNU_IESPEJA:
            nejausa_pozicija(sparnu_bonuss, min_y=50, atstarpe_x=65, atstarpe_y=65)
            sparni_redzami = True

        if not ledus_redzams and random.random() < LEDUS_IESPEJA:
            nejausa_pozicija(ledus_bonuss, min_y=50, atstarpe_x=65, atstarpe_y=65)
            ledus_redzams = True

        # Sadursmes ar bonusiem
        if sparni_redzami and speletajs.colliderect(sparnu_bonuss):
            speletajs_atrums = PAMATA_ATRUMS * 1.5
            sparnu_beigas_laiks = pasreizejais_laiks + SPARNU_ILGUMS
            sparni_redzami = False

        if ledus_redzams and speletajs.colliderect(ledus_bonuss):
            for sk in skersli:
                sk["vx"] = 0
                sk["vy"] = 0
            ledus_beigas_laiks = pasreizejais_laiks + LEDUS_ILGUMS
            ledus_redzams = False

        # C) Sadursme ar monētu
        if speletajs.colliderect(moneta):
            punkti += 1
            nejausa_pozicija(moneta, min_y=50, atstarpe_x=45, atstarpe_y=45)

        # Sadursme ar šķēršļiem
        for sk in skersli:
            if speletajs.colliderect(sk["rect"]):
                dzivibas -= 1
                atiestatit_skerslus()
                break

        # Pauzes ieslēgšana ar ESC
        if taustini[pygame.K_ESCAPE]:
            spele_pauzeta = True
            pygame.time.delay(150)

    # D) Zīmēšana uz ekrāna
    norade = mazais_fonts.render(
        f"controls - arrows or WASD | Goal - {UZVARAS_PUNKTI}p", True, (200, 200, 200)
    )
    ekrans.blit(bilde_fons, (0, 0))

    # Visu šķēršļu zīmēšana ar ciklu
    for sk in skersli:
        ekrans.blit(bilde_skerslis, sk["rect"])

    ekrans.blit(bilde_moneta, moneta)

    if sparni_redzami:
        ekrans.blit(bilde_sparni, sparnu_bonuss)
    if ledus_redzams:
        ekrans.blit(bilde_ledus, ledus_bonuss)

    ekrans.blit(bilde_speletajs, speletajs)

    # Dzīvību (siržu) zīmēšana ar for ciklu
    for i in range(dzivibas):
        ekrans.blit(bilde_sirds, (220 + i * 40, -15))

    teksts = fonts.render(f"Points: {punkti}", True, TEKSTA_KRASA)
    ekrans.blit(teksts, (15, 12))
    ekrans.blit(norade, (15, AUGSTUMS - 30))

    # Aktīvo bonusu taimeri
    if sparnu_beigas_laiks > pasreizejais_laiks and punkti < UZVARAS_PUNKTI:
        atlikusas_sekundes = (sparnu_beigas_laiks - pasreizejais_laiks) / 1000
        sparnu_teksts = mazais_fonts.render(f"Speed 1.5x: {atlikusas_sekundes:.1f}s", True, TEKSTA_KRASA)
        ekrans.blit(sparnu_teksts, (15, 42))

    if ledus_beigas_laiks > pasreizejais_laiks and punkti < UZVARAS_PUNKTI:
        atlikusas_sekundes = (ledus_beigas_laiks - pasreizejais_laiks) / 1000
        ledus_teksts = mazais_fonts.render(f"Bricks frozen: {atlikusas_sekundes:.1f}s", True, TEKSTA_KRASA)
        ekrans.blit(ledus_teksts, (15, 58))

    # Pauzes ekrāns
    if spele_pauzeta:
        overlay = pygame.Surface((PLATUMS, AUGSTUMS), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        ekrans.blit(overlay, (0, 0))

        pauze = fonts.render("GAME PAUSED", True, TEKSTA_KRASA)
        ekrans.blit(pauze, (PLATUMS // 2 - pauze.get_width() // 2, 75))
        atsakt = fonts.render("PRESS ENTER OR SPACE TO RESUME", True, TEKSTA_KRASA)
        ekrans.blit(atsakt, (PLATUMS // 2 - atsakt.get_width() // 2, 125))

        if taustini[pygame.K_RETURN] or taustini[pygame.K_SPACE]:
            spele_pauzeta = False
            pygame.time.delay(150)

    # Zaudēšanas ekrāns
    elif dzivibas <= 0:
        overlay = pygame.Surface((PLATUMS, AUGSTUMS), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        ekrans.blit(overlay, (0, 0))

        zaudeji = fonts.render("YOU LOSE!", True, (255, 0, 0))
        ekrans.blit(zaudeji, (PLATUMS // 2 - zaudeji.get_width() // 2, AUGSTUMS // 2 - 45))

        meginat = fonts.render("PRESS SPACE TO TRY AGAIN", True, (255, 0, 0))
        ekrans.blit(meginat, (PLATUMS // 2 - meginat.get_width() // 2, AUGSTUMS // 2 + 40))

        if taustini[pygame.K_SPACE]:
            atiestatit_speli()
            pygame.time.delay(150)

    # Uzvaras ekrāns
    elif punkti >= UZVARAS_PUNKTI:
        overlay = pygame.Surface((PLATUMS, AUGSTUMS), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        ekrans.blit(overlay, (0, 0))

        uzvara = fonts.render("YOU WIN!", True, UZVARAS_KRASA)
        ekrans.blit(uzvara, (PLATUMS // 2 - uzvara.get_width() // 2, AUGSTUMS // 2 - 45))

        iziet = fonts.render("PRESS ESC TO EXIT", True, UZVARAS_KRASA)
        ekrans.blit(iziet, (PLATUMS // 2 - iziet.get_width() // 2, AUGSTUMS // 2 + 5))

        meginat = fonts.render("OR PRESS SPACE TO TRY AGAIN", True, UZVARAS_KRASA)
        ekrans.blit(meginat, (PLATUMS // 2 - meginat.get_width() // 2, AUGSTUMS // 2 + 40))

        if taustini[pygame.K_SPACE]:
            atiestatit_speli()
            pygame.time.delay(150)
        if taustini[pygame.K_ESCAPE]:
            darbojas = False

    pygame.display.flip()
    pulkstenis.tick(60)

pygame.mixer.music.stop()
pygame.quit()