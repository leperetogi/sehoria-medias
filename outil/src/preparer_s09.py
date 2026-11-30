# -*- coding: utf-8 -*-
"""Semaine 09 — images du carrousel « Tout bouge » (photo plein cadre) et de la phrase B.

Entrées (téléchargées par GitHub le 30/11 ; texte et photos envoyés à Togi le 29/11 à 20 h 04, publiés selon la règle
des 24 h) :
- U77-napoleon-hd : Jacques-Louis David, Bonaparte franchissant le Grand-Saint-Bernard (manteau rouge, cheval gris
  pommelé), reproduction Wikimedia Commons « Napoleon at the Great St. Bernard - Jacques-Louis David - Google Cultural
  Institute », domaine public, 4897 × 5850. Signature et date sur le poitrail du cheval (« L. DAVID. F. ANNO X REIP »,
  vers x 1150-1950, y 2530-2640) effacées (§5, §6) ; noms gravés dans les rochers (y ≥ 4950) hors cadre ;
- U78-doute (Rajudin Hax, AuLREH98tOE) : p. 2 ;
- U79-escalier (Justin Chrn, PMX0mFlbxII) : p. 3 et page 7 de la version signature, retourné (vue d'en haut : le sens
  n'existe pas) pour que le damier tombe au-dessus du texte ;
- U80-remet-lunettes (stefan moertl, 7Dg_koQtulg) : p. 4 ;
- U81-rue (Tim Bernhard, ChOl7LwYLy0) : p. 5 ;
- U82-etui (Robert Torres, x6BFZQ_2YEw) : B1, étui ouvert et lunettes détourés.
Téléchargées, non utilisées : U77b (version de Malmaison), U77c, U83 à U86 (rechanges).
Sorties : assets/decoupes/S09-*.jpg (pages 1080 × 1350) et U82.png."""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preparer_photos import SRC, OUT
from preparer_s03 import garder_plus_grand, enregistrer
from preparer_s04 import masque
from preparer_s08 import recadrer

W, H = 1080, 1350


def napoleon_sans_signature():
    """Repeint la bande rouge du poitrail en cuir uni : « L. DAVID. F. ANNO X » (signature et date) disparaît.
    La bande suit une courbe (points relevés sur l'image) ; seuls ses pixels rouges ou dorés sont repeints, le pelage
    blanc et la crinière grise restent. Le bout « REIP », dans l'ombre de la crinière, n'est ni une date ni un nom."""
    im = cv2.imread(str(SRC / "U77-napoleon-hd.jpg"))
    c = np.polyfit(POINTS_BANDE[:, 0], POINTS_BANDE[:, 1], 2)
    z = im.astype(np.int16)
    xs = range(1195, 1905)
    couleurs = {}
    for x in xs:
        yc = np.polyval(c, x)
        px = z[int(yc - 17):int(yc + 18), x]
        b, g, r = px[:, 0], px[:, 1], px[:, 2]
        rouge = (r - g > 30) & (g < 80) & (r < 170)
        if rouge.sum() >= 4:
            couleurs[x] = np.median(px[rouge], axis=0)
    moyenne = np.median(np.array(list(couleurs.values())), axis=0)
    out = im.copy()
    zone = np.zeros(im.shape[:2], np.uint8)
    for x in xs:
        proches = [couleurs[v] for v in range(x - 31, x + 32) if v in couleurs]
        col = np.median(np.array(proches), axis=0) if proches else moyenne
        yc = np.polyval(c, x)
        for y in range(int(yc - 17), int(yc + 18)):
            b, g, r = z[y, x]
            if r - g > 22 and not (r > 200 and g > 185 and b > 165):
                out[y, x] = np.clip(col * (1 - 0.18 * (abs(y - yc) / 17) ** 2), 0, 255).astype(np.uint8)
        zone[int(yc - 17):int(yc + 18), x] = 255
    out = np.where(zone[..., None] > 0, cv2.GaussianBlur(out, (5, 5), 0), out)
    return Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB))


def napoleon():
    im = napoleon_sans_signature()
    im.save(OUT / "U77-sans-signature.jpg", quality=95)
    recadrer(im, CADRE_N1, "S09-N1")      # p. 1 : le cavalier, le manteau, la tête du cheval cabré
    recadrer(im, CADRE_N6, "S09-N6")      # p. 6 : le visage
    recadrer(im, CADRE_N7, "S09-N7")      # p. 7 : le bras levé, le bicorne, le visage


def pages_photos():
    im = Image.open(SRC / "U78-doute.jpg").convert("RGB")                       # 1600 × 2400
    recadrer(im, CADRE_P2, "S09-P2")
    im = Image.open(SRC / "U79-escalier.jpg").convert("RGB").rotate(180)       # 1600 × 2400, retourné
    recadrer(im, CADRE_P3, "S09-P3")
    recadrer(im, CADRE_SIG7, "S09-SIG7")
    im = Image.open(SRC / "U80-remet-lunettes.jpg").convert("RGB")             # 2400 × 1600
    recadrer(im, CADRE_P4, "S09-P4")
    im = Image.open(SRC / "U81-rue.jpg").convert("RGB")                        # 1600 × 2400
    recadrer(im, CADRE_P5, "S09-P5")


def etui():
    """U82 : étui blanc ouvert et ses lunettes, détourés pour la phrase B (l'enceinte du fond disparaît)."""
    im = Image.open(SRC / "U82-etui.jpg").convert("RGB").crop(CADRE_ETUI)
    alpha = garder_plus_grand(masque(im), aire_min=20000)
    enregistrer(im, alpha, "U82")
    print("U82")


# Réglés à l'œil sur les photos téléchargées (planches de contrôle du 30/11)
POINTS_BANDE = np.array([(1220, 2602), (1430, 2578), (1630, 2580), (1790, 2594), (1880, 2602)], float)
CADRE_N1 = (1000, 250, 4600, 4750)       # visage vers y 290-330 de la page, au-dessus du titre
CADRE_N6 = (2320, 775, 3720, 2525)       # le visage et le bicorne en haut de page
CADRE_N7 = (1700, 500, 3700, 3000)       # la main levée en haut, le visage au tiers
CADRE_P2 = (150, 550, 1550, 2300)        # les yeux au tiers, la main sur le nez
CADRE_P3 = (0, 400, 1600, 2400)          # (image retournée) le damier au-dessus du texte
CADRE_SIG7 = (0, 200, 1600, 2200)
CADRE_P4 = (660, 0, 1940, 1600)          # le visage et la main qui remet les lunettes
CADRE_P5 = (160, 600, 1600, 2400)        # la tête tournée de profil, au-dessus du texte
CADRE_ETUI = (120, 640, 1880, 1800)

if __name__ == "__main__":
    napoleon()
    pages_photos()
    etui()
