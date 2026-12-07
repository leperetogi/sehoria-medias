# -*- coding: utf-8 -*-
"""Semaine 10 — images du carrousel « Celui qui attend » (photo plein cadre) et de la phrase B.

Entrées (téléchargées par GitHub le 7/12 ; texte et photos envoyés à Togi le 6/12 à 20 h 14, publiés selon la règle
des 24 h) :
- U87-vague-hd : Katsushika Hokusai, La Grande Vague (vers 1831), reproduction Wikimedia Commons
  « Tsunami by hokusai 19th century », domaine public, 3859 × 2594. Le cartouche du titre (x 200-340, y 170-730) et la
  signature (x 60-160, y 400-780), en haut à gauche, restent hors cadre (x ≥ 700) ;
- U88-montre (Fortune Vieyra, QEjNXiYAOYg) : p. 2 ;
- U89-porte (Tahsin Labib, S9wvZz4iZYA) : p. 3 ;
- U90-gousset (Andrik Langfield, 0rTCXZM7Xfo) : p. 4, cadran sans nom ;
- U91-montures (Scott Van Daalen, UsALNdok2m4) : p. 5 et page 7 de la version signature ; « CE DESIGNED IN USA » sur
  les branches de gauche (x < 650) et le logo « gx » sur un verre de démonstration (x 1045-1080, y 1245-1280) restent
  hors cadre ;
- U92-reveil (insung yoon, w2JtIQQXoRU) : B1, réveil détouré, cadran sans nom.
Téléchargées, non utilisées : U87b (6000 px, couleurs ternes), U87c (restaurée, ciel blanchi), U93 à U96 (rechanges).
Sorties : assets/decoupes/S10-*.jpg (pages 1080 × 1350) et U92.png."""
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


def vague():
    im = Image.open(SRC / "U87-vague-hd.jpg").convert("RGB")                  # 3859 × 2594
    recadrer(im, CADRE_N1, "S10-N1")      # p. 1 : la vague entière, ses griffes et le mont Fuji
    recadrer(im, CADRE_N6, "S10-N6")      # p. 6 : la crête et ses griffes
    recadrer(im, CADRE_N7, "S10-N7")      # p. 7 : les griffes, serrées


def pages_photos():
    im = Image.open(SRC / "U88-montre.jpg").convert("RGB")                    # 1600 × 2400
    recadrer(im, CADRE_P2, "S10-P2")
    im = Image.open(SRC / "U89-porte.jpg").convert("RGB")                     # 1595 × 2400
    recadrer(im, CADRE_P3, "S10-P3")
    im = Image.open(SRC / "U90-gousset.jpg").convert("RGB")                   # 1920 × 2400
    recadrer(im, CADRE_P4, "S10-P4")
    im = Image.open(SRC / "U91-montures.jpg").convert("RGB")                  # 2400 × 1600
    recadrer(im, CADRE_P5, "S10-P5")
    recadrer(im, CADRE_SIG7, "S10-SIG7")


def reveil():
    """U92 : le réveil noir et blanc, détouré pour la phrase B (le fond blanc disparaît).
    Le cadran est aussi blanc que le fond : le masque le trouait. On y ajoute le disque du boîtier (cercle relevé par
    cv2.HoughCircles sur le recadrage : centre (508, 743), rayon 340)."""
    im = Image.open(SRC / "U92-reveil.jpg").convert("RGB").crop(CADRE_REVEIL)
    alpha = masque(im)
    disque = np.zeros_like(alpha)
    cv2.circle(disque, CENTRE_CADRAN, RAYON_CADRAN, 255, -1, lineType=cv2.LINE_AA)
    alpha = garder_plus_grand(np.maximum(alpha, disque), aire_min=20000)
    enregistrer(im, alpha, "U92")
    print("U92")


# Réglés à l'œil sur les photos téléchargées (planches de contrôle du 7/12)
CADRE_N1 = (720, 0, 2792, 2590)         # la crête en haut, le Fuji sous le titre ; cartouche et signature hors cadre
CADRE_N6 = (1250, 200, 2450, 1700)      # le creux de la vague et les griffes en haut de page
CADRE_N7 = (1700, 450, 2500, 1450)      # les griffes en gros plan
CADRE_P2 = (0, 250, 1600, 2250)         # le visage et la montre au-dessus du texte
CADRE_P3 = (0, 100, 1592, 2090)         # la silhouette dans l'encadrement, la tête au tiers
CADRE_P4 = (480, 760, 1680, 2260)       # la montre en haut de page, la chaîne qui descend du bord
CADRE_P5 = (708, 0, 1700, 1240)         # les montures nettes ; inscriptions et logo hors cadre
CADRE_SIG7 = (1100, 0, 2100, 1250)
CADRE_REVEIL = (700, 180, 1700, 1400)
CENTRE_CADRAN, RAYON_CADRAN = (508, 743), 336

if __name__ == "__main__":
    vague()
    pages_photos()
    reveil()
