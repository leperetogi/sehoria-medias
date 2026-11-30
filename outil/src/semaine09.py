# -*- coding: utf-8 -*-
"""Semaine 09 — carrousel du jeudi 3/12 (12 h 30 ; page LinkedIn 8 h 30) et phrase du samedi 5/12 (8 h 30).
Seule source du texte des pages.

Lancée par la tâche hebdomadaire (dimanche 29/11, 19 h 45). Sujet choisi par Claude : le client qui revient quelques
jours après la livraison, « j'ai l'impression que tout bouge » (souvent une première paire de progressifs). Type
avant / après (S08 : pas à pas), pilier « Vendre à la table de vente ». Jamais traité, ni en carrousel ni dans les
vidéos de Togi. Texte, légendes et photos envoyés à Togi le 29/11 à 20 h 04 ; aucune réponse : publiés tel quel le
30/11 (règle des 24 h). Ligne de crédit raccourcie à la fabrication (« … le Grand-Saint-Bernard » se coupait au trait
d'union).
Page 1 : Bonaparte franchissant le Grand-Saint-Bernard de David (domaine public) : le cheval cabré, « tout bouge ».

Balisage : [[mot]] souligné · ~ espace insécable. Traits d'union ordinaires (le U+2011 n'existe pas dans Poppins).
Opticiens vouvoyés ; phrase B sans « tu » ni « vous »."""

SEMAINE = "09"

PHOTOS = {
    "U77": {"sujet": "Jacques-Louis David, Bonaparte franchissant le Grand-Saint-Bernard, domaine public "
                     "(A1-01, A1-06, A1-07) ; signature, date et noms gravés dans les rochers hors cadre",
            "id": "Commons : Napoleon_at_the_Great_St._Bernard_-_Jacques-Louis_David_-_Google_Cultural_Institute.jpg",
            "auteur": "Jacques-Louis David"},
    "U78": {"sujet": "Jeune homme à lunettes rondes, la main sur le nez, l'air pas convaincu (A1-02)",
            "id": "AuLREH98tOE", "auteur": "Rajudin Hax", "url": "https://unsplash.com/photos/AuLREH98tOE"},
    "U79": {"sujet": "Escalier en colimaçon vu d'en haut (A1-03, A1s-07)", "id": "PMX0mFlbxII",
            "auteur": "Justin Chrn", "url": "https://unsplash.com/photos/PMX0mFlbxII"},
    "U80": {"sujet": "Homme barbu qui remet ses lunettes en place, fond rouge sombre (A1-04)", "id": "7Dg_koQtulg",
            "auteur": "stefan moertl", "url": "https://unsplash.com/photos/7Dg_koQtulg"},
    "U81": {"sujet": "Homme à lunettes dans la rue, la tête tournée de profil (A1-05)", "id": "ChOl7LwYLy0",
            "auteur": "Tim Bernhard", "url": "https://unsplash.com/photos/ChOl7LwYLy0"},
    "U82": {"sujet": "Étui blanc ouvert, lunettes noires dedans, détouré (B1)", "id": "x6BFZQ_2YEw",
            "auteur": "Robert Torres", "url": "https://unsplash.com/photos/x6BFZQ_2YEw"},
}

CREDIT_P1 = "David · Bonaparte franchissant les Alpes"
CTA_SIGNATURE = "Construit par un opticien, pour les opticiens"
PARTAGE = "À partager avec votre équipe"

SUIVRE_TITRE = "Un conseil pour votre magasin, chaque semaine."
SUIVRE_BANDE = "chaque semaine."
SUIVRE_ACTION = "Suivez Sehoria"
SUIVRE_RAISON = "Pour ne pas rater le prochain."
SUIVRE_IG = "Un conseil pour votre magasin, chaque semaine~: suivez @sehoria.fr."
SUIVRE_FB = "Un conseil pour votre magasin, chaque semaine~: suivez la page Sehoria."
SUIVRE_LI = "Un conseil pour votre magasin, chaque semaine~: suivez la page Sehoria."

ENREGISTRER = "Enregistrez-le~: au prochain «~tout bouge~», vous saurez quoi répondre."

PAGES = [
    {"type": "accroche", "photo": "S09-N1", "coin": "À enregistrer", "credit": CREDIT_P1,
     "titre": "«~Avec mes nouvelles lunettes, j’ai l’impression que tout bouge.~» Une phrase suffit pour le perdre.",
     "bande": "Une phrase suffit pour le perdre.", "glisser": "Faites glisser"},
    {"type": "point", "photo": "S09-P2", "titre": "Avant~: «~Il faut vous habituer.~»", "bande": "Avant~:",
     "corps": "C’est souvent vrai. Mais quand on le dit trop vite, il entend~: «~Débrouillez-vous.~» "
              "Et il repart inquiet.",
     "relance": "Et à la place~?"},
    {"type": "point", "photo": "S09-P3", "titre": "Après~1~: «~Qu’est-ce qui bouge, exactement~?~»",
     "bande": "Après~1~:",
     "corps": "Faites-le asseoir et laissez-le tout raconter. De loin~? De près~? Dans l’escalier~? Sur les côtés~?",
     "relance": "Et avant de rassurer~?"},
    {"type": "point", "photo": "S09-P4", "titre": "Après~2~: vérifiez avant de rassurer.", "bande": "Après~2~:",
     "corps": "Si la monture a bougé de quelques millimètres, les verres ne sont plus à leur place. "
              "Réglez-la devant lui.",
     "relance": "Tout est réglé~?"},
    {"type": "point", "photo": "S09-P5", "titre": "Après~3~: deux conseils et un rendez-vous.", "bande": "Après~3~:",
     "corps": "«~Portez-les toute la journée. Tournez la tête plutôt que les yeux. Revenez dans une semaine~: "
              "on refait le point.~»",
     "relance": "À retenir"},
    {"type": "chute", "photo": "S09-N6",
     "titre": "Il n’est pas venu se plaindre. Il est venu pour être rassuré.",
     "bande": "Il est venu pour être rassuré.", "enregistrer": ENREGISTRER},
    {"type": "suivre", "photo": "S09-N7"},
]

PAGES_SIGNATURE = PAGES[:6] + [{"type": "signature", "photo": "S09-SIG7", "nom": "Arnaud",
                                "metier": "Opticien depuis 16 ans", "partage": PARTAGE + "."}]

HABITUDE = ("«~Avec mes nouvelles lunettes, j’ai l’impression que tout bouge.~» On l’entend souvent après une "
            "première paire de progressifs. Le réflexe~: «~Il faut vous habituer.~» C’est souvent vrai. Mais quand "
            "on le dit trop vite, le client entend~: «~Débrouillez-vous.~»\n\n")
LISTE_LI = (
    "À la place~:\n"
    "→ Faites-le asseoir et demandez~: «~Qu’est-ce qui bouge, exactement~?~» De loin, de près, dans l’escalier, "
    "sur les côtés~?\n"
    "→ Vérifiez avant de rassurer~: si la monture a bougé de quelques millimètres, les verres ne sont plus à leur "
    "place. Réglez-la devant lui.\n"
    "→ Deux conseils et un rendez-vous~: «~Portez-les toute la journée. Tournez la tête plutôt que les yeux. "
    "Revenez dans une semaine~: on refait le point.~»\n\n")
CHUTE = "Il n’est pas venu se plaindre. Il est venu pour être rassuré.\n\n"

PUBLICATIONS = [
    {
        "id": "S09-A1", "format": "A", "pilier": "Vendre à la table de vente (le client qui revient : « tout bouge »)",
        "type": "avant / après, format photo plein cadre", "slug": "tout-bouge",
        "titre": "« Tout bouge »", "palette": "photo", "pages": PAGES, "fin": "suivre",
        "legendes": {
            "instagram": (
                ENREGISTRER + "\n"
                "«~Avec mes nouvelles lunettes, j’ai l’impression que tout bouge.~» Demandez ce qui bouge, vérifiez "
                "la monture, puis donnez deux conseils et un rendez-vous.\n\n"
                + SUIVRE_IG + "\n\n"
                "#opticien #opticienne #magasindoptique #verresprogressifs #conseilclient"),
            "linkedin": ENREGISTRER + "\n\n" + HABITUDE + LISTE_LI + CHUTE + SUIVRE_LI,
        },
        "musique": "Reel court : muet sur Instagram (son tendance ajouté par Togi), notre musique sur Facebook",
    },
    {
        "id": "S09-A1s", "format": "A", "pilier": "Version signature du profil LinkedIn de Togi (marque 7211637)",
        "type": "signature", "slug": "tout-bouge-signature", "titre": "« Tout bouge »",
        "palette": "photo", "pages": PAGES_SIGNATURE, "fin": "signature",
        "legendes": {
            "linkedin": ("Une phrase qu’on entend souvent, quelques jours après la livraison.\n\n" + HABITUDE
                         + LISTE_LI + CHUTE + "À partager avec votre équipe."),
        },
    },
    {
        "id": "S09-B1", "format": "B", "pilier": "Vendre à la table de vente (phrase)", "slug": "encore-confiance",
        "titre": "La phrase qui porte — encore confiance", "palette": "violet",
        "pages": [
            {"type": "phrase", "photo": "U82", "phrase": "Un client qui revient fâché nous fait encore confiance.",
             "chute": "Sinon, il serait allé ailleurs."},
        ],
        "legendes": {
            "instagram": (
                "Un client qui revient fâché nous fait encore confiance. Sinon, il serait allé ailleurs.\n"
                "À partager avec votre équipe.\n\n"
                "#opticien #opticienne #magasindoptique #equipedevente"),
            "linkedin": (
                "Samedi, un client revient avec ses lunettes neuves~: «~Ça ne va pas.~» Il aurait pu ne rien dire et "
                "aller ailleurs la prochaine fois. Il est revenu. On le fait asseoir, on l’écoute jusqu’au bout, et on "
                "le remercie d’être revenu.\n\n"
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
