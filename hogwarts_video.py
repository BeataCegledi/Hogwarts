"""
Hogwarts-Online – Vorstellungsvideo (ca. 1:30 Min)
Benötigte Pakete: pip install moviepy pillow
Bilder-Ordner: C:/Users/Student/Desktop/Projekte/LF10/Hogwarts/images/
"""

from moviepy import *
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import os

# ─────────────────────────────────────────────
# KONFIGURATION – hier kannst du alles anpassen
# ─────────────────────────────────────────────

IMG_DIR = r"C:/Users/Student/Desktop/Projekte/LF10/Hogwarts/images/"
OUTPUT   = r"C:/Users/Student/Desktop/Projekte/LF10/Hogwarts/hogwarts_video.mp4"
W, H     = 1280, 720
FPS      = 24

# Szenen: (Bildname, Anzeigedauer in Sek., Titelzeile, Untertitel)
SZENEN = [
    (
        "Hogwarts-schule.png",
        8,
        "Hogwarts-Online",
        "Die berühmteste Zauberschule der Welt"
    ),
    (
        "haeuser-hogwarts.png",
        7,
        "Vier Häuser",
        "Jeder Schüler findet seinen Platz"
    ),
    (
        "gryffindor-hogwarts.png",
        5,
        "Gryffindor",
        "Mut & Tapferkeit"
    ),
    (
        "hufflepuff-hogwarts.png",
        5,
        "Hufflepuff",
        "Treue & Fleiß"
    ),
    (
        "ravenclaw-hogwarts.png",
        5,
        "Ravenclaw",
        "Weisheit & Wissen"
    ),
    (
        "slytherin-hogwarts.png",
        5,
        "Slytherin",
        "Ehrgeiz & List"
    ),
    (
        "zauberbuch-hogwarts.png",
        8,
        "Web-Magie & Code",
        "HTML · CSS · JavaScript"
    ),
    (
        "Hogwarts-Logo.png",
        7,
        "Hogwarts-Online",
        "Dein Brief ist angekommen. Bist du bereit? 🪄"
    ),
]

# ─────────────────────────────────────────────
# HILFSFUNKTIONEN
# ─────────────────────────────────────────────

def lade_bild(dateiname, breite=W, hoehe=H):
    """Bild laden, auf 1280x720 skalieren, RGB sicherstellen."""
    pfad = os.path.join(IMG_DIR, dateiname)
    img  = Image.open(pfad).convert("RGB")
    img  = img.resize((breite, hoehe), Image.LANCZOS)
    return np.array(img)


def text_auf_bild(frame_arr, titel, untertitel):
    """PIL-Text über ein numpy-Frame legen."""
    img  = Image.fromarray(frame_arr).convert("RGBA")
    draw = ImageDraw.Draw(img)

    # Schriftarten (Fallback auf Standard, wenn keine TTF vorhanden)
    try:
        font_gross  = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 64)
        font_klein  = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 36)
    except Exception:
        font_gross  = ImageFont.load_default()
        font_klein  = ImageFont.load_default()

    # Halbtransparenter schwarzer Balken unten
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    bal     = ImageDraw.Draw(overlay)
    bal.rectangle([(0, H - 220), (W, H)], fill=(0, 0, 0, 160))
    img = Image.alpha_composite(img, overlay)
    draw = ImageDraw.Draw(img)

    # Titel
    bbox_t = draw.textbbox((0, 0), titel, font=font_gross)
    tx = (W - (bbox_t[2] - bbox_t[0])) // 2
    draw.text((tx + 2, H - 195 + 2), titel, font=font_gross, fill=(0, 0, 0, 200))  # Schatten
    draw.text((tx,     H - 195),     titel, font=font_gross, fill=(255, 215, 0, 255))  # Gold

    # Untertitel
    bbox_u = draw.textbbox((0, 0), untertitel, font=font_klein)
    ux = (W - (bbox_u[2] - bbox_u[0])) // 2
    draw.text((ux, H - 115), untertitel, font=font_klein, fill=(220, 220, 220, 230))

    return np.array(img.convert("RGB"))


def erstelle_szene(dateiname, dauer, titel, untertitel):
    """Eine Szene: Bild + Text + Fade-in/out."""
    basis = lade_bild(dateiname)

    def make_frame(t):
        frame = basis.copy()
        # Fade-in (erste 0.8 Sek) und Fade-out (letzte 0.8 Sek)
        alpha = min(t / 0.8, 1.0, (dauer - t) / 0.8)
        frame_text = text_auf_bild(frame, titel, untertitel)
        # Alpha-Blending mit schwarzem Hintergrund
        schwarz = np.zeros_like(frame_text)
        blended = (alpha * frame_text + (1 - alpha) * schwarz).astype(np.uint8)
        return blended

    return VideoClip(make_frame, duration=dauer).with_fps(FPS)


# ─────────────────────────────────────────────
# HAUPTPROGRAMM
# ─────────────────────────────────────────────

print("🎬 Hogwarts-Video wird erstellt...")
print(f"   Bildordner : {IMG_DIR}")
print(f"   Ausgabe    : {OUTPUT}")
print()

szenen_clips = []
for i, (bild, dauer, titel, untertitel) in enumerate(SZENEN):
    print(f"  Szene {i+1}/{len(SZENEN)}: {titel} ({bild})")
    clip = erstelle_szene(bild, dauer, titel, untertitel)
    szenen_clips.append(clip)

print("\n  Szenen werden zusammengefügt...")
final = concatenate_videoclips(szenen_clips, method="compose")

print("  Video wird gespeichert (das dauert 1-2 Minuten)...")
final.write_videofile(
    OUTPUT,
    fps=FPS,
    codec="libx264",
    audio=False,
    logger="bar"
)

print(f"\n✅ Fertig! Video gespeichert: {OUTPUT}")
print(f"   Länge: {final.duration:.1f} Sekunden")
