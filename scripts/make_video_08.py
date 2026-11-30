# Vidéo 08 « QR code RESEAUX » (ordre spécial de Ben, 30/11/2026, opération « 7 jours, 7 langues ») — version ANGLAISE.
# Copie de make_video_06.py : mêmes format/cadrage, textes en anglais (repris de src/components/SellLanding.astro, locale en), QR vers https://livriko.com/en/reseaux.
# Même format que la vidéo 02 : 1080x1920, 30 fps, zone sûre x 150-930 / y 260-1440, aucun élément > 760 px, tout centré.
# Usage : python3 -I scripts/make_video_06.py DOSSIER_SORTIE [test]
import sys, os, subprocess, math, random
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
TEST = len(sys.argv) > 2 and sys.argv[2] == "test"
W, H, FPS = 1080, 1920, 30
DUREE = 30.0
N = int(DUREE * FPS)  # 900 images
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
URL = "https://livriko.com/en/reseaux"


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

# ---------- QR code vers EXACTEMENT https://livriko.com/reseaux, correction H ----------
p = cv2.QRCodeEncoder.Params()
p.correction_level = cv2.QRCodeEncoder_CORRECT_LEVEL_H
qr = cv2.QRCodeEncoder.create(p).encode(URL)  # modules + zone calme de 4 modules incluse
n = qr.shape[0]
QR_W = 680  # carré blanc (≥ 600 px), marge blanche comprise
scale = QR_W // n
qr_big = cv2.resize(qr, (n * scale, n * scale), interpolation=cv2.INTER_NEAREST)
carre = Image.new("RGBA", (QR_W, QR_W), (255, 255, 255, 255))
off = (QR_W - n * scale) // 2
carre.paste(Image.fromarray(qr_big).convert("RGBA"), (off, off))
carre = rounded(carre, 26)
cadre = Image.new("RGBA", (QR_W + 20, QR_W + 20), (0, 0, 0, 0))
ImageDraw.Draw(cadre).rounded_rectangle((0, 0, QR_W + 19, QR_W + 19), radius=34, fill=OR)
cadre.alpha_composite(carre, (10, 10))  # cadre doré 700 px, QR blanc 680 px

def fleche():
    im = Image.new("RGBA", (90, 90), (0, 0, 0, 0))
    ImageDraw.Draw(im).polygon([(10, 20), (80, 20), (45, 80)], fill=OR)
    return im


# ---------- plans : (début s, fin s, fond, éléments, zoom) ; élément = (image, y, départ en images, animation) ----------
def fond_or():
    # ouverture différente de la vidéo 06 : grand bandeau doré + éventail de 3 couvertures anglaises
    bg = fond()
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle((172, 276, 908, 700), radius=40, fill=OR)
    return bg


def eventail():
    im = Image.new("RGBA", (760, 560), (0, 0, 0, 0))
    for nm, ang, x, y in (("kit-boutique-en.jpg", 9, 0, 60), ("vacances-famille-en.jpg", -9, 430, 60), ("planner-2027-en.jpg", 0, 215, 0)):
        c = cover(nm, 300).rotate(ang, expand=True, resample=Image.BICUBIC)
        c = c.resize((int(c.size[0] * 0.92), int(c.size[1] * 0.92)), Image.LANCZOS) if ang else c
        im.alpha_composite(c, (max(0, min(760 - c.size[0], x if ang <= 0 or x == 0 else x)), y))
    return im


plans = []
# P1 0-4 s : grand titre, complet dès l'image 0 (miniature lisible)
e = [(text_img("Sell your PDFs", F(BOLD, 100), NUIT), 300, 0, "none"),
     (text_img("on LIVRIKO", F(BOLD, 112), NUIT, stroke=2), 440, 0, "none"),
     (pill("Digital book marketplace", F(BOLD, 34), bg=NUIT, fg=OR, px=30, py=12), 610, 0, "none"),
     (eventail(), 760, 0, "none"),
     (text_img("Keep 85% of every sale", F(BOLD, 50), OR), 1350, 0, "none")]
plans.append((0, 4, fond_or(), e, True))
# P2 4-9 s : l'offre de base (chips de la page : Free sign-up · 5 MB free for 3 months · No credit card)
e = [(pill("FOR SELLERS", F(BOLD, 36), bg=OR, fg=NUIT, px=36, py=14), 300, 0, "fade"),
     (logo_rond, 420, 6, "pop"),
     (pill("Free sign-up", F(BOLD, 60), bg=OR, fg=NUIT, px=50, py=22), 700, 14, "pop"),
     (text_img("5 MB for 3 months", F(BOLD, 66), BLANC), 880, 26, "slide"),
     (pill("No credit card", F(BOLD, 54), outline=OR, fg=OR, px=46, py=20, ow=6), 1040, 38, "pop"),
     (text_img("Upload your PDF, it goes live.", F(MED, 38), DOUX), 1230, 50, "fade")]
plans.append((4, 9, fond(), e, True))
# P3 9-14 s : l'exemple réel de la page vendeur (Planner 2027, 7,90 €)
e = [(pill("A REAL EXAMPLE", F(BOLD, 36), bg=OR, fg=NUIT, px=36, py=14), 290, 0, "fade"),
     (cover("planner-2027-en.jpg", 250), 390, 6, "slide"),
     (text_img("Your book sells for €7.90", F(BOLD, 58), BLANC), 790, 18, "fade"),
     (fleche(), 885, 28, "fade"),
     (text_img("You receive", F(BOLD, 56), DOUX), 1000, 36, "fade"),
     (pill("€6.71  (85%)", F(BOLD, 84), bg=OR, fg=NUIT, px=56, py=20), 1090, 44, "pop"),
     (text_img("LIVRIKO keeps 15%, payment fees included", F(MED, 30), DOUX), 1290, 56, "fade")]
plans.append((9, 14, fond(), e, True))
# P4 14-18 s : le cadeau du QR code
e = [(text_img("Scan the QR code", F(BOLD, 76), BLANC), 330, 0, "slide"),
     (text_img("+ 5 MB free", F(BOLD, 100), OR, stroke=2), 520, 10, "pop"),
     (text_img("for 6 months", F(BOLD, 76), BLANC), 700, 20, "slide"),
     (pill("Only 100 places", F(BOLD, 62), bg=OR, fg=NUIT, px=50, py=22), 900, 32, "pop"),
     (text_img("on top of the 3-month trial", F(MED, 40), DOUX), 1090, 44, "fade")]
plans.append((14, 18, fond(), e, True))
# P5 18-28 s : QR code FIXE et immobile 10 s (aucune animation, aucun zoom)
e = [(text_img("Scan me", F(BOLD, 56), OR), 268, 0, "none"),
     (cadre, 360, 0, "none"),
     (text_img("livriko.com/en/reseaux", F(BOLD, 64), BLANC), 1080, 0, "none"),
     (text_img("or enter the code RESEAUX", F(BOLD, 46), OR), 1210, 0, "none"),
     (text_img("when you sign up", F(BOLD, 46), OR), 1285, 0, "none")]
plans.append((18, 28, fond(), e, False))
# P6 28-30 s : logo + lien + appel à l'action (≥ 1,5 s)
e = [(logo_rond, 330, 0, "none"),
     (logo_txt(150), 570, 0, "none"),
     (pill("livriko.com/en/reseaux", F(BOLD, 50), outline=OR, fg=OR, px=44, py=20, ow=6), 800, 0, "none"),
     (text_img("Your first PDF:", F(BOLD, 60), BLANC), 1010, 0, "none"),
     (text_img("when does it go on sale?", F(BOLD, 52), BLANC), 1100, 0, "none")]
plans.append((28, 30, fond(), e, True))

plans = [(a, b, bg, [(fit(im), y, st, k) for (im, y, st, k) in els], z) for (a, b, bg, els, z) in plans]
for a, b, bg, els, z in plans:  # contrôle de cadrage
    for im, y, st, k in els:
        x = (W - im.size[0]) // 2
        assert im.size[0] <= MAXW and x >= SAFE_X0 and x + im.size[0] <= SAFE_X1 and y >= SAFE_Y0 and y + im.size[1] <= SAFE_Y1, (a, im.size, y)

_r = random.Random(29)
ETOILES = [(_r.randint(SAFE_X0, SAFE_X1), _r.uniform(0, H), _r.uniform(25, 60), _r.randint(2, 5), _r.uniform(0, 6.28)) for _ in range(40)]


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
    plan = next(pl for pl in plans if pl[0] <= t < pl[1]) if t < 30 else plans[-1]
    a, b, bg, els, zoom = plan
    lf = fi - int(a * FPS)
    frame = bg.copy()
    if zoom:
        paillettes(frame, fi)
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
    for fi in (0, 200, 350, 500, 600, 800, 890):
        render(fi).save(f"{OUT}/test_{fi:03d}.png")
    print("test ok", n, scale)
else:
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", str(DUREE), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
           "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "64k", "-shortest", "-movflags", "+faststart", f"{OUT}/video_sans_son.mp4"]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(N):
        pr.stdin.write(render(fi).tobytes())
    pr.stdin.close(); pr.wait()
    print("video ok")
