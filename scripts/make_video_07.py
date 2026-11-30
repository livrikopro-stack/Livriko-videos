# Vidéo 07 « Le calendrier de l'Avent LIVRIKO » (demande de Ben, 30/11/2026) : effets de Noël, SANS musique.
# Textes repris de la page du calendrier de l'Avent du site (captures de Ben du 30/11).
# Même format que la vidéo 02 : 1080x1920, 30 fps, zone sûre x 150-930 / y 260-1440, aucun élément > 760 px, tout centré.
# Usage : python3 -I scripts/make_video_07.py DOSSIER_SORTIE [test]
import sys, os, subprocess, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = sys.argv[1]
TEST = len(sys.argv) > 2 and sys.argv[2] == "test"
W, H, FPS = 1080, 1920, 30
DUREE = 28.0
N = int(DUREE * FPS)
HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "references") + "/"
SAFE_X0, SAFE_X1, SAFE_Y0, SAFE_Y1 = 150, 930, 260, 1440
MAXW = 760
BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
MED = "/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"
SERIF = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
NUIT = (7, 14, 38)
NUIT2 = (16, 30, 78)
OR = (231, 184, 90)
BLANC = (255, 255, 255)
DOUX = (190, 205, 255)
ROUGE = (190, 70, 62)
VERT = (72, 138, 98)
BLEU = (38, 58, 120)
LAMPES = [(231, 184, 90), (200, 70, 62), (72, 150, 98), (90, 130, 220)]


def F(p, s):
    return ImageFont.truetype(p, s)


def vgrad(c0, c1):
    a = np.linspace(0, 1, H)[:, None, None]
    arr = (np.array(c0)[None, None, :] * (1 - a) + np.array(c1)[None, None, :] * a)
    return Image.fromarray(np.repeat(arr, W, axis=1).astype(np.uint8), "RGB")


def fond():
    bg = vgrad(NUIT, NUIT2).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.ellipse((-260, 1180, 420, 1860), fill=(231, 184, 90, 22))
    d.ellipse((700, 120, 1300, 720), fill=(130, 170, 255, 18))
    bg.alpha_composite(ov)
    return bg


def text_img(txt, font, fill, pad=8, stroke=0):
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    b = d0.textbbox((0, 0), txt, font=font, stroke_width=stroke)
    w, h = b[2] - b[0] + pad * 2, b[3] - b[1] + pad * 2
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - b[0], pad - b[1]), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=fill)
    return im


def logo_txt(size):
    return text_img("LIVRIKO", F(BOLD, size), OR, stroke=max(2, size // 22))


def pill(txt, font, bg=None, fg=BLANC, outline=None, px=44, py=20, ow=5):
    t = text_img(txt, font, fg, pad=0)
    w, h = t.size[0] + px * 2, t.size[1] + py * 2
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=bg, outline=outline, width=ow if outline else 0)
    im.alpha_composite(t, (px, py))
    return im


def fit(im):
    if im.size[0] <= MAXW:
        return im
    r = MAXW / im.size[0]
    return im.resize((MAXW, max(1, int(im.size[1] * r))), Image.LANCZOS)


def sucre_orge(w=760, h=34):
    # bande rayée rouge et verte (comme sur la page du calendrier)
    im = Image.new("RGBA", (w, h), (255, 255, 255, 255)); d = ImageDraw.Draw(im)
    for i in range(-2, w // 40 + 3):
        x = i * 80
        d.polygon([(x, h), (x + 34, 0), (x + 64, 0), (x + 30, h)], fill=VERT)
        d.polygon([(x + 30, h), (x + 64, 0), (x + 74, 0), (x + 40, h)], fill=ROUGE)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=255)
    im.putalpha(m)
    return im


def cadeau(num, taille, couleur):
    # case du calendrier : paquet cadeau avec ruban doré et numéro
    im = Image.new("RGBA", (taille, taille), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, taille - 1, taille - 1), radius=int(taille * 0.16), fill=couleur)
    r = max(6, taille // 14)
    c = taille // 2
    d.rectangle((c - r, 0, c + r, taille), fill=OR)
    d.rectangle((0, c - r, taille, c + r), fill=OR)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, taille - 1, taille - 1), radius=int(taille * 0.16), fill=255)
    im.putalpha(m)
    d = ImageDraw.Draw(im)
    rr = int(taille * 0.24)
    d.ellipse((c - rr, c - rr, c + rr, c + rr), fill=NUIT, outline=OR, width=4)
    f = F(BOLD, int(taille * 0.26))
    b = d.textbbox((0, 0), str(num), font=f)
    d.text((c - (b[2] + b[0]) / 2, c - (b[3] + b[1]) / 2), str(num), font=f, fill=BLANC)
    return im


def ligne_cadeau(gros, petit):
    # bloc d'un cadeau à gagner : texte en gros + précision, sur fond translucide
    t1 = text_img(gros, F(BOLD, 50), OR)
    t2 = text_img(petit, F(MED, 34), BLANC)
    w = min(MAXW, max(t1.size[0], t2.size[0]) + 60)
    h = t1.size[1] + t2.size[1] + 34
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), radius=26, fill=(255, 255, 255, 22), outline=OR, width=3)
    im.alpha_composite(t1, ((w - t1.size[0]) // 2, 12))
    im.alpha_composite(t2, ((w - t2.size[0]) // 2, 12 + t1.size[1] + 4))
    return im


logo_rond = Image.open(REF + "logo.png").convert("RGB").crop((222, 222, 1032, 1032)).resize((180, 180), Image.LANCZOS)
lm = Image.new("L", (180, 180), 0); ImageDraw.Draw(lm).ellipse((0, 0, 179, 179), fill=255)
logo_rond = logo_rond.convert("RGBA"); logo_rond.putalpha(lm)

COUL = [ROUGE, VERT, BLEU]
plans = []  # (début, fin, éléments, guirlande) ; élément = (image, x ou None, y, départ, animation)
# P1 0-4 s : titre complet dès l'image 0 (miniature lisible)
e = [(logo_rond, None, 330, 0, "none"),
     (text_img("Le calendrier", F(SERIF, 100), BLANC), None, 540, 0, "none"),
     (text_img("de l'Avent", F(SERIF, 100), BLANC), None, 670, 0, "none"),
     (logo_txt(130), None, 820, 0, "none"),
     (sucre_orge(), None, 1040, 0, "none"),
     (pill("Du 1er au 24 décembre", F(BOLD, 52), bg=OR, fg=NUIT, px=46, py=20), None, 1140, 0, "none")]
plans.append((0, 4, e, True))
# P2 4-8 s : le principe
e = [(cadeau(1, 230, ROUGE), None, 380, 0, "pop"),
     (text_img("Une surprise offerte", F(BOLD, 72), BLANC), None, 700, 10, "slide"),
     (text_img("chaque jour", F(BOLD, 86), OR, stroke=2), None, 810, 18, "pop"),
     (text_img("une idée, un conseil, une astuce", F(MED, 40), DOUX), None, 1000, 30, "fade"),
     (text_img("pour vos fêtes", F(MED, 40), DOUX), None, 1060, 36, "fade")]
plans.append((4, 8, e, True))
# P3 8-14 s : les 24 cases qui apparaissent une à une
T, G = 172, 14
x0 = (W - (4 * T + 3 * G)) // 2
y0 = 296
e = []
for i in range(24):
    col, row = i % 4, i // 4
    e.append((cadeau(i + 1, T, COUL[i % 3]), x0 + col * (T + G), y0 + row * (T + G), 3 + i * 5, "pop"))
plans.append((8, 14, e, False))
# P4 14-21 s : les cadeaux à gagner (vrais textes de la page)
e = [(text_img("Les cadeaux à gagner", F(BOLD, 64), BLANC), None, 345, 0, "slide"),
     (ligne_cadeau("100 Mo de stockage à vie", "9 jours : les 2, 4, 6, 8, 10, 12, 14, 16 et 18"), None, 475, 10, "pop"),
     (ligne_cadeau("200 Mo de stockage à vie", "4 jours : les 3, 9, 15 et 21"), None, 715, 30, "pop"),
     (ligne_cadeau("500 Mo pendant 1 an", "le 24 décembre"), None, 955, 50, "pop"),
     (ligne_cadeau("Le livre du jour offert", "10 jours : les 1, 5, 7, 11, 13, 17, 19, 20, 22 et 23"), None, 1195, 70, "pop")]
plans.append((14, 21, e, True))
# P5 21-25 s : la règle
e = [(text_img("Le premier inscrit", F(BOLD, 72), BLANC), None, 380, 0, "slide"),
     (text_img("qui tente sa chance", F(BOLD, 72), BLANC), None, 490, 8, "slide"),
     (text_img("gagne le cadeau", F(BOLD, 80), OR, stroke=2), None, 640, 16, "pop"),
     (text_img("du jour", F(BOLD, 80), OR, stroke=2), None, 750, 22, "pop"),
     (pill("Un seul cadeau par personne", F(BOLD, 44), outline=OR, fg=OR, px=40, py=18, ow=5), None, 950, 34, "pop"),
     (text_img("adresse e-mail confirmée obligatoire", F(MED, 36), DOUX), None, 1090, 44, "fade")]
plans.append((21, 25, e, True))
# P6 25-28 s : ouverture + lien
e = [(logo_rond, None, 330, 0, "none"),
     (text_img("Ouverture", F(BOLD, 80), BLANC), None, 560, 0, "none"),
     (text_img("le 1er décembre", F(BOLD, 80), OR, stroke=2), None, 670, 0, "none"),
     (sucre_orge(600, 30), None, 850, 0, "none"),
     (logo_txt(120), None, 940, 0, "none"),
     (pill("livriko.com/avent", F(BOLD, 60), bg=OR, fg=NUIT, px=56, py=22), None, 1140, 0, "none")]
plans.append((25, 28, e, True))

plans = [(a, b, [(fit(im), x, y, st, k) for (im, x, y, st, k) in els], g) for (a, b, els, g) in plans]
for a, b, els, g in plans:  # contrôle de cadrage
    for im, x, y, st, k in els:
        xx = (W - im.size[0]) // 2 if x is None else x
        assert im.size[0] <= MAXW and xx >= SAFE_X0 and xx + im.size[0] <= SAFE_X1 and y >= SAFE_Y0 and y + im.size[1] <= SAFE_Y1, (a, im.size, xx, y)

FOND = fond()
_r = random.Random(7)
NEIGE = [(_r.uniform(0, W), _r.uniform(0, H), _r.uniform(40, 110), _r.uniform(2, 6), _r.uniform(0, 6.28), _r.uniform(15, 40)) for _ in range(110)]
# guirlande lumineuse : fil + 9 ampoules, dans la zone sûre, en haut
GX = [SAFE_X0 + 20 + i * (SAFE_X1 - SAFE_X0 - 40) / 8 for i in range(9)]


def guirlande_y(x):
    return 272 + 18 * math.sin((x - SAFE_X0) / (SAFE_X1 - SAFE_X0) * math.pi)


def decor(frame, fi, avec_guirlande):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    t = fi / FPS
    for x, y0, sp, r, ph, amp in NEIGE:  # neige qui tombe en ondulant
        y = (y0 + sp * t) % H
        xx = x + amp * math.sin(ph + t * 1.3)
        d.ellipse((xx - r, y - r, xx + r, y + r), fill=(255, 255, 255, 170))
    if avec_guirlande:
        pts = [(x, guirlande_y(x)) for x in np.linspace(SAFE_X0 + 4, SAFE_X1 - 4, 60)]
        d.line(pts, fill=(120, 130, 170, 255), width=3)
        halo = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dh = ImageDraw.Draw(halo)
        for i, x in enumerate(GX):
            y = guirlande_y(x) + 6
            c = LAMPES[i % 4]
            on = 0.55 + 0.45 * (0.5 + 0.5 * math.sin(t * 4 + i * 1.7))  # clignotement
            dh.ellipse((x - 26, y - 6, x + 26, y + 46), fill=c + (int(110 * on),))
            d.rounded_rectangle((x - 5, y - 6, x + 5, y + 4), radius=2, fill=(150, 150, 160, 255))
            d.ellipse((x - 11, y + 2, x + 11, y + 34), fill=tuple(int(v * (0.6 + 0.4 * on)) for v in c) + (255,))
        frame.alpha_composite(halo.filter(ImageFilter.GaussianBlur(10)))
    frame.alpha_composite(ov)


def ease(t):
    t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3


def render(fi):
    t = fi / FPS
    plan = next((pl for pl in plans if pl[0] <= t < pl[1]), plans[-1])
    a, b, els, gl = plan
    lf = fi - int(a * FPS)
    frame = FOND.copy()
    decor(frame, fi, gl)
    for im, x, y, start, kind in els:
        xx = (W - im.size[0]) // 2 if x is None else x
        if kind == "none":
            frame.alpha_composite(im, (xx, y)); continue
        p = ease((lf - start) / 10.0)
        if p <= 0:
            continue
        src, px, py = im, xx, y
        if kind == "slide":
            py = y + int((1 - p) * 60)
        elif kind == "fade":
            py = y + int((1 - p) * 20)
        elif kind == "pop":
            s = 0.8 + 0.2 * p
            nw, nh = max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))
            src = im.resize((nw, nh), Image.BICUBIC); px = xx + (im.size[0] - nw) // 2; py = y + (im.size[1] - nh) // 2
        if p < 1:
            al = src.getchannel("A").point(lambda v: int(v * p)); src = src.copy(); src.putalpha(al)
        frame.alpha_composite(src, (px, py))
    out = frame.convert("RGB")
    z = 1 + 0.02 * (lf / ((b - a) * FPS))  # léger zoom lent
    cw, ch = W / z, H / z
    box = ((W - cw) / 2, (H - ch) * 0.4, (W + cw) / 2, (H - ch) * 0.4 + ch)
    return out.resize((W, H), Image.BICUBIC, box=box)


if TEST:
    for fi in (0, 200, 400, 560, 700, 790, 835):
        render(fi).save(f"{OUT}/test_{fi:03d}.png")
    print("test ok")
else:
    # sans musique (demande de Ben) : piste audio silencieuse pour la compatibilité des réseaux
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", str(DUREE), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
           "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "64k", "-shortest", "-movflags", "+faststart", f"{OUT}/07-calendrier-avent-livriko.mp4"]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(N):
        pr.stdin.write(render(fi).tobytes())
    pr.stdin.close(); pr.wait()
    print("video ok")
