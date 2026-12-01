# Vidéo 09 « Calendrier de l'Avent, jour 1 » (ordre de Ben, 01/12/2026) : annonce du calendrier (un cadeau à gagner chaque jour) + jour 1.
# Même format que la vidéo 02 : 1080x1920, 30 fps, zone sûre x 150-930 / y 260-1440, aucun élément > 760 px, tout centré.
# Usage : python3 -I scripts/make_video_06.py DOSSIER_SORTIE [test]
import sys, os, subprocess, math, random
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
TEST = len(sys.argv) > 2 and sys.argv[2] == "test"
W, H, FPS = 1080, 1920, 30
DUREE = 24.0
N = int(DUREE * FPS)
HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "references") + "/"
COV = os.path.join(HERE, "..", "couvertures") + "/"
SAFE_X0, SAFE_X1, SAFE_Y0, SAFE_Y1 = 150, 930, 260, 1440
MAXW = 760
BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
MED = "/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"
NUIT = (7, 14, 38)        # #070E26
NUIT2 = (16, 30, 78)
OR = (231, 184, 90)       # #E7B85A
BLANC = (255, 255, 255)
DOUX = (150, 180, 255)
URL = "https://livriko.com/avent/jour-1"
ROUGE = (122, 22, 28)
ROUGE2 = (160, 32, 38)


def F(p, s):
    return ImageFont.truetype(p, s)


def vgrad(c0, c1):
    a = np.linspace(0, 1, H)[:, None, None]
    arr = (np.array(c0)[None, None, :] * (1 - a) + np.array(c1)[None, None, :] * a)
    arr = np.repeat(arr, W, axis=1).astype(np.uint8)
    return Image.fromarray(arr, "RGB")


def fond():
    bg = vgrad(NUIT, NUIT2).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.ellipse((-260, 1180, 420, 1860), fill=(231, 184, 90, 24))
    d.ellipse((700, 120, 1300, 720), fill=(130, 170, 255, 20))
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
    # logo LIVRIKO en lettres épaisses dorées (Poppins Bold + contour de même couleur)
    return text_img("LIVRIKO", F(BOLD, size), OR, stroke=max(2, size // 22))


def pill(txt, font, bg=None, fg=BLANC, outline=None, px=44, py=20, ow=5):
    t = text_img(txt, font, fg, pad=0)
    w, h = t.size[0] + px * 2, t.size[1] + py * 2
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=bg, outline=outline, width=ow if outline else 0)
    im.alpha_composite(t, (px, py))
    return im


def rounded(im, r):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.size[0] - 1, im.size[1] - 1), radius=r, fill=255)
    o = im.convert("RGBA"); o.putalpha(m)
    return o


def cover(name, w):
    c = Image.open(COV + name).convert("RGB")
    c = c.resize((w, int(c.size[1] * w / c.size[0])), Image.LANCZOS)
    fr = Image.new("RGBA", (c.size[0] + 14, c.size[1] + 14), (0, 0, 0, 0))
    ImageDraw.Draw(fr).rounded_rectangle((0, 0, fr.size[0] - 1, fr.size[1] - 1), radius=16, fill=OR)
    fr.alpha_composite(rounded(c, 10), (7, 7))
    return fr


def fit(im):
    if im.size[0] <= MAXW:
        return im
    r = MAXW / im.size[0]
    return im.resize((MAXW, max(1, int(im.size[1] * r))), Image.LANCZOS)


logo_rond = Image.open(REF + "logo.png").convert("RGB").crop((222, 222, 1032, 1032)).resize((200, 200), Image.LANCZOS)
lm = Image.new("L", (200, 200), 0); ImageDraw.Draw(lm).ellipse((0, 0, 199, 199), fill=255)
logo_rond = logo_rond.convert("RGBA"); logo_rond.putalpha(lm)


def fond_rouge():
    bg = vgrad(ROUGE2, ROUGE).convert("RGBA")
    d = ImageDraw.Draw(bg)
    # guirlande lumineuse en haut de la zone sûre
    cols = [(231, 184, 90), (220, 80, 70), (110, 190, 120), (250, 240, 210)]
    d.line((150, 300, 930, 300), fill=OR, width=3)
    for i, x in enumerate(range(175, 930, 62)):
        d.ellipse((x - 12, 300, x + 12, 336), fill=cols[i % 4])
    return bg


def grille():
    # 24 cases du calendrier, la case 1 ouverte (dorée)
    im = Image.new("RGBA", (740, 500), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = F(BOLD, 44)
    cw, ch, g = 110, 70, 16
    for k in range(24):
        r, c = divmod(k, 6)
        x, y = c * (cw + g), r * (ch + 56)
        box = (x, y, x + cw, y + ch + 40)
        if k == 0:
            d.rounded_rectangle(box, radius=16, fill=OR)
            col = NUIT
        else:
            d.rounded_rectangle(box, radius=16, fill=(16, 30, 78), outline=OR, width=3)
            col = BLANC
        t = str(k + 1)
        b = d.textbbox((0, 0), t, font=f)
        d.text((x + (cw - (b[2] - b[0])) / 2 - b[0], y + (ch + 40 - (b[3] - b[1])) / 2 - b[1]), t, font=f, fill=col)
    return im


plans = []
# P1 0-4 s : couverture de la case 1 dès l'image 0 (fond rouge de Noël, titre en gros)
e = [(text_img("Calendrier de l'Avent", F(BOLD, 72), BLANC), 365, 0, "none"),
     (pill("JOUR 1 OUVERT", F(BOLD, 46), bg=OR, fg=NUIT, px=40, py=16), 480, 0, "none"),
     (cover("les-24-lettres-du-pere-noel-fr.jpg", 380), 600, 0, "none"),
     (text_img("Une surprise offerte jusqu'à Noël", F(BOLD, 44), OR), 1230, 0, "none")]
plans.append((0, 4, fond_rouge(), e, True))
# P2 4-8 s : le principe (textes de la page d'accueil)
e = [(logo_txt(110), 330, 0, "none"),
     (text_img("Une surprise offerte", F(BOLD, 72), BLANC), 560, 4, "slide"),
     (text_img("chaque jour jusqu'à Noël", F(BOLD, 64), BLANC), 660, 10, "slide"),
     (pill("+ un cadeau à gagner", F(BOLD, 56), bg=OR, fg=NUIT, px=40, py=20), 860, 22, "pop"),
     (text_img("Du 1er au 24 décembre", F(MED, 46), DOUX), 1060, 34, "fade")]
plans.append((4, 8, fond(), e, True))
# P3 8-13 s : la surprise du jour 1
e = [(pill("AUJOURD'HUI · JOUR 1", F(BOLD, 40), bg=OR, fg=NUIT, px=36, py=14), 300, 0, "fade"),
     (text_img("Écrire sa lettre", F(BOLD, 84), BLANC), 430, 6, "slide"),
     (text_img("au Père Noël", F(BOLD, 84), OR, stroke=2), 545, 12, "slide"),
     (text_img("À retenir", F(BOLD, 50), DOUX), 760, 24, "fade"),
     (text_img("Limitez la liste à sept cadeaux", F(MED, 42), BLANC), 850, 30, "fade"),
     (text_img("Ajoutez un cadeau à offrir", F(MED, 42), BLANC), 930, 38, "fade"),
     (text_img("Postez la lettre en famille", F(MED, 42), BLANC), 1010, 46, "fade")]
plans.append((8, 13, fond(), e, True))
# P4 13-18 s : le cadeau du jour
e = [(pill("CADEAU DU JOUR", F(BOLD, 44), bg=OR, fg=NUIT, px=40, py=16), 370, 0, "fade"),
     (cover("les-24-lettres-du-pere-noel-fr.jpg", 300), 490, 6, "pop"),
     (text_img("Livre offert au premier inscrit", F(BOLD, 48), BLANC), 1050, 18, "fade"),
     (text_img("qui tente sa chance", F(BOLD, 48), BLANC), 1120, 24, "fade"),
     (text_img("Un seul cadeau par personne", F(MED, 38), DOUX), 1220, 34, "fade")]
plans.append((13, 18, fond_rouge(), e, True))
# P5 18-22 s : les 24 cases, d'autres cadeaux arrivent
e = [(text_img("Une case par jour", F(BOLD, 70), BLANC), 300, 0, "slide"),
     (grille(), 430, 6, "pop"),
     (text_img("Demain, une nouvelle surprise", F(BOLD, 50), OR), 1000, 20, "fade"),
     (text_img("et un autre cadeau à gagner", F(BOLD, 50), OR), 1075, 26, "fade")]
plans.append((18, 22, fond(), e, True))
# P6 22-24 s : logo + lien + appel à l'action
e = [(logo_rond, 330, 0, "none"),
     (logo_txt(140), 570, 0, "none"),
     (pill("livriko.com/avent", F(BOLD, 60), outline=OR, fg=OR, px=48, py=20, ow=6), 790, 0, "none"),
     (text_img("Tu ouvres la case 1 ?", F(BOLD, 64), BLANC), 1010, 0, "none"),
     (text_img("Lien dans la bio", F(BOLD, 52), DOUX), 1110, 0, "none")]
plans.append((22, 24, fond(), e, True))

plans = [(a, b, bg, [(fit(im), y, st, k) for (im, y, st, k) in els], z) for (a, b, bg, els, z) in plans]
for a, b, bg, els, z in plans:  # contrôle de cadrage
    for im, y, st, k in els:
        x = (W - im.size[0]) // 2
        assert im.size[0] <= MAXW and x >= SAFE_X0 and x + im.size[0] <= SAFE_X1 and y >= SAFE_Y0 and y + im.size[1] <= SAFE_Y1, (a, im.size, y)

_r = random.Random(1)
NEIGE = [(_r.uniform(0, W), _r.uniform(0, H), _r.uniform(40, 110), _r.uniform(2, 6), _r.uniform(0, 6.28)) for _ in range(90)]


def neige(frame, fi):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for x0, y0, sp, r, ph in NEIGE:
        y = (y0 + sp * fi / FPS) % H
        x = x0 + 18 * math.sin(ph + fi / 25.0)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 150))
    frame.alpha_composite(ov)


_r2 = random.Random(29)
ETOILES = [(_r2.randint(SAFE_X0, SAFE_X1), _r.uniform(0, H), _r.uniform(25, 60), _r.randint(2, 5), _r.uniform(0, 6.28)) for _ in range(0)]


def paillettes(frame, fi):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for x, y0, sp, r, ph in ETOILES:
        y = (y0 - sp * fi / FPS) % H  # paillettes dorées qui montent doucement
        a = int(70 + 60 * math.sin(ph + fi / 9.0))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(231, 184, 90, max(0, a)))
    frame.alpha_composite(ov)


def ease(t):
    t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3


def render(fi):
    t = fi / FPS
    plan = next(pl for pl in plans if pl[0] <= t < pl[1]) if t < DUREE else plans[-1]
    a, b, bg, els, zoom = plan
    lf = fi - int(a * FPS)
    frame = bg.copy()
    neige(frame, fi)
    for im, y, start, kind in els:
        if kind == "none":
            frame.alpha_composite(im, ((W - im.size[0]) // 2, y)); continue
        p = ease((lf - start) / 12.0)
        if p <= 0:
            continue
        src, xx, yy = im, (W - im.size[0]) // 2, y
        if kind == "slide":
            yy = y + int((1 - p) * 60)
        elif kind == "fade":
            yy = y + int((1 - p) * 20)
        elif kind == "pop":
            s = 0.84 + 0.16 * p
            nw, nh = max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))
            src = im.resize((nw, nh), Image.BICUBIC); xx = (W - nw) // 2; yy = y + (im.size[1] - nh) // 2
        if p < 1:
            al = src.getchannel("A").point(lambda v: int(v * p)); src = src.copy(); src.putalpha(al)
        frame.alpha_composite(src, (xx, yy))
    out = frame.convert("RGB")
    if zoom:  # léger zoom lent (pas sur le plan du QR code)
        z = 1 + 0.02 * (lf / ((b - a) * FPS))
        cw, ch = W / z, H / z
        box = ((W - cw) / 2, (H - ch) * 0.4, (W + cw) / 2, (H - ch) * 0.4 + ch)
        out = out.resize((W, H), Image.BICUBIC, box=box)
    return out


if TEST:
    for fi in (0, 180, 330, 480, 610, 700):
        render(fi).save(f"{OUT}/test_{fi:03d}.png")
    print("test ok")
else:
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", str(DUREE), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
           "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "64k", "-shortest", "-movflags", "+faststart", f"{OUT}/video_sans_son.mp4"]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(N):
        pr.stdin.write(render(fi).tobytes())
    pr.stdin.close(); pr.wait()
    print("video ok")
