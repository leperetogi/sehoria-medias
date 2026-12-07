# -*- coding: utf-8 -*-
"""Semaine 10 — carrousel du jeudi 10/12 (12 h 30 ; page LinkedIn 8 h 30) et phrase du samedi 12/12 (8 h 30).
Seule source du texte des pages.

Lancée par la tâche hebdomadaire (dimanche 6/12, 19 h 48). Sujet choisi par Claude : le samedi de décembre, quand
les clients arrivent tous en même temps ; les trois choses qui rendent l'attente plus longue (personne ne l'a vu,
il ne sait pas combien de temps, il n'a rien à faire) et la phrase qui règle chacune. Type liste (S09 : avant /
après), pilier « Vendre à la table de vente » (l'accueil). Jamais traité en carrousel (S03-A2 parlait de préparer le
samedi, S03-B1 du bonjour) ni dans les vidéos de Togi. Le carrousel Sehoria de décembre est prévu en S11 (17/12).
Page 1 : La Grande Vague de Hokusai (domaine public) : « ils arrivent tous en même temps ».

Texte, légendes et photos envoyés à Togi le 6/12 à 20 h 14 ; aucune réponse : publiés tel quel le 7/12 (règle des
24 h).
Balisage : [[mot]] souligné · ~ espace insécable. Traits d'union ordinaires (le U+2011 n'existe pas dans Poppins).
Opticiens vouvoyés ; phrase B sans « tu » ni « vous »."""

SEMAINE = "10"

PHOTOS = {
    "U87": {"sujet": "Hokusai, La Grande Vague (vers 1831), domaine public (A1-01, A1-06, A1-07) ; cartouche du titre "
                     "et signature (en haut à gauche) hors cadre",
            "id": "Commons : Tsunami_by_hokusai_19th_century.jpg", "auteur": "Katsushika Hokusai"},
    "U88": {"sujet": "Homme qui regarde sa montre, adossé à un mur (A1-02)", "id": "QEjNXiYAOYg",
            "auteur": "Fortune Vieyra", "url": "https://unsplash.com/photos/QEjNXiYAOYg"},
    "U89": {"sujet": "Homme de dos, debout dans l'encadrement d'une porte (A1-03)", "id": "S9wvZz4iZYA",
            "auteur": "Tahsin Labib", "url": "https://unsplash.com/photos/S9wvZz4iZYA"},
    "U90": {"sujet": "Montre à gousset suspendue à sa chaîne (A1-04)", "id": "0rTCXZM7Xfo",
            "auteur": "Andrik Langfield", "url": "https://unsplash.com/photos/0rTCXZM7Xfo"},
    "U91": {"sujet": "Montures de couleur sur un présentoir mural (A1-05, A1s-07)", "id": "UsALNdok2m4",
            "auteur": "Scott Van Daalen", "url": "https://unsplash.com/photos/UsALNdok2m4"},
    "U92": {"sujet": "Réveil noir et blanc, détouré (B1)", "id": "w2JtIQQXoRU",
            "auteur": "insung yoon", "url": "https://unsplash.com/photos/w2JtIQQXoRU"},
}

CREDIT_P1 = "Hokusai · La Grande Vague"
CTA_SIGNATURE = "Construit par un opticien, pour les opticiens"
PARTAGE = "À partager avec votre équipe"

SUIVRE_TITRE = "Un conseil pour votre magasin, chaque semaine."
SUIVRE_BANDE = "chaque semaine."
SUIVRE_ACTION = "Suivez Sehoria"
SUIVRE_RAISON = "Pour ne pas rater le prochain."
SUIVRE_IG = "Un conseil pour votre magasin, chaque semaine~: suivez @sehoria.fr."
SUIVRE_FB = "Un conseil pour votre magasin, chaque semaine~: suivez la page Sehoria."
SUIVRE_LI = "Un conseil pour votre magasin, chaque semaine~: suivez la page Sehoria."

ENVOYER = "Envoyez-le à votre équipe~: samedi, quand le magasin sera plein, chacun saura quoi faire."

PAGES = [
    {"type": "accroche", "photo": "S10-N1", "coin": "À partager", "credit": CREDIT_P1,
     "titre": "Samedi de décembre~: les clients arrivent tous en même temps. Et celui qui attend finit par partir.",
     "bande": "Et celui qui attend finit par partir.", "glisser": "Faites glisser"},
    {"type": "point", "photo": "S10-P2", "titre": "Cinq minutes sans un mot, c’est long.", "bande": "c’est long.",
     "corps": "Il regarde l’heure, puis la porte. Trois choses rendent l’attente plus longue. "
              "Chacune se règle en une phrase.",
     "relance": "La première~?"},
    {"type": "point", "photo": "S10-P3", "titre": "Raison~1~: personne ne~l’a~vu.", "bande": "Raison~1~:",
     "corps": "Même occupé, levez les yeux et dites-lui~: «~Bonjour, je suis à vous dans un instant.~»",
     "relance": "Un instant, c’est combien~?"},
    {"type": "point", "photo": "S10-P4", "titre": "Raison~2~: il ne sait pas combien de temps.",
     "bande": "Raison~2~:",
     "corps": "Donnez-lui un temps~: «~Dix minutes, à~peu~près.~» Si c’est plus long, revenez le~lui~dire.",
     "relance": "Et en attendant~?"},
    {"type": "point", "photo": "S10-P5", "titre": "Raison~3~: il n’a rien à faire.", "bande": "Raison~3~:",
     "corps": "«~En attendant, essayez les nouvelles montures, sur ce mur.~» Les minutes passent plus vite, "
              "et il choisit déjà.",
     "relance": "À retenir"},
    {"type": "chute", "photo": "S10-N6",
     "titre": "Il oubliera les dix minutes. Il se souviendra qu’on~l’a~vu.",
     "bande": "Il se souviendra qu’on~l’a~vu.", "enregistrer": ENVOYER},
    {"type": "suivre", "photo": "S10-N7"},
]

PAGES_SIGNATURE = PAGES[:6] + [{"type": "signature", "photo": "S10-SIG7", "nom": "Arnaud",
                                "metier": "Opticien depuis 16 ans", "partage": PARTAGE + "."}]

SCENE = ("Le samedi, en décembre, les clients arrivent tous en même temps. Cinq minutes sans un mot, c’est long. "
         "Celui qui attend regarde l’heure, puis la porte. Et il finit par partir.\n\n")
LISTE_LI = (
    "Trois choses rendent l’attente plus longue. Chacune se règle en une phrase~:\n"
    "→ Personne ne l’a vu. Même occupé, levez les yeux~: «~Bonjour, je suis à vous dans un instant.~»\n"
    "→ Il ne sait pas combien de temps. Donnez-lui un temps~: «~Dix minutes, à peu près.~» Si c’est plus long, "
    "revenez le lui dire.\n"
    "→ Il n’a rien à faire. «~En attendant, essayez les nouvelles montures, sur ce mur.~» Les minutes passent plus "
    "vite, et il choisit déjà.\n\n")
CHUTE = "Il oubliera les dix minutes. Il se souviendra qu’on l’a vu.\n\n"

PUBLICATIONS = [
    {
        "id": "S10-A1", "format": "A", "pilier": "Vendre à la table de vente (l'accueil : le client qui attend)",
        "type": "liste, format photo plein cadre", "slug": "celui-qui-attend",
        "titre": "Celui qui attend", "palette": "photo", "pages": PAGES, "fin": "suivre",
        "legendes": {
            "instagram": (
                ENVOYER + "\n"
                "Un client qu’on laisse attendre sans un mot finit par partir. Dites-lui bonjour tout de suite, "
                "donnez-lui un temps, et proposez-lui d’essayer des montures en attendant.\n\n"
                + SUIVRE_IG + "\n\n"
                "#opticien #opticienne #magasindoptique #accueilclient #conseilclient"),
            "linkedin": ENVOYER + "\n\n" + SCENE + LISTE_LI + CHUTE + SUIVRE_LI,
        },
        "musique": "Reel court : muet sur Instagram (son tendance ajouté par Togi), notre musique sur Facebook",
    },
    {
        "id": "S10-A1s", "format": "A", "pilier": "Version signature du profil LinkedIn de Togi (marque 7211637)",
        "type": "signature", "slug": "celui-qui-attend-signature", "titre": "Celui qui attend",
        "palette": "photo", "pages": PAGES_SIGNATURE, "fin": "signature",
        "legendes": {
            "linkedin": ("Une scène qu’on connaît tous en décembre.\n\n" + SCENE + LISTE_LI + CHUTE
                         + "À partager avec votre équipe."),
        },
    },
    {
        "id": "S10-B1", "format": "B", "pilier": "Vendre à la table de vente (phrase)", "slug": "premier-sourire",
        "titre": "La phrase qui porte — le premier sourire", "palette": "violet",
        "pages": [
            {"type": "phrase", "photo": "U92", "phrase": "Le dernier client du samedi n’a pas vu les autres.",
             "chute": "Pour lui, c’est le premier sourire de la journée."},
        ],
        "legendes": {
            "instagram": (
                "Le dernier client du samedi n’a pas vu les autres. Pour lui, c’est le premier sourire de la journée.\n"
                "À partager avec votre équipe.\n\n"
                "#opticien #opticienne #magasindoptique #equipedevente"),
            "linkedin": (
                "Samedi, en fin de journée~: on a vu passer beaucoup de monde, on est fatigués. Le client qui entre à "
                "ce moment-là ne le sait pas. Pour lui, c’est le premier sourire de la journée. Même accueil qu’à "
                "l’ouverture.\n\n"
                "À partager avec votre équipe."),
        },
        "musique": "Reel Facebook de 8 s (musique originale) ; image seule sur Instagram et LinkedIn",
    },
]


def legende_facebook(pub):
    """Charte §3 : la légende Instagram sans mots-clés ; « suivez @sehoria.fr » devient « suivez la page Sehoria ».
    Depuis le 22/11 : aucun lien dans la légende d'un Reel Facebook (le Reel S07 avec lien : 1 vue)."""
    t = pub["legendes"]["instagram"]
    t = "\n".join(l for l in t.split("\n") if not l.startswith("#")).rstrip()
    t = t.replace(SUIVRE_IG, SUIVRE_FB)
    assert "http" not in t and "sehoria.fr" not in t.replace("@sehoria.fr", ""), pub["id"]
    return t


for _p in PUBLICATIONS:
    if "instagram" in _p["legendes"]:
        _p["legendes"]["facebook"] = legende_facebook(_p)

SLUGS = {p["id"]: p["slug"] for p in PUBLICATIONS}
