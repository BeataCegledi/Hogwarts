# 🪄 Hogwarts-Online

> Eine interaktive Webseite zum Thema Hogwarts mit HTML, CSS und Video-Animation — entwickelt im Rahmen der Berufsschulausbildung zur Fachinformatikerin Anwendungsentwicklung (Lernfeld 10).

## 📋 Projektbeschreibung

Hogwarts-Online ist eine thematische Webpräsentation, die die Zauberschule Hogwarts in ein modernes Web-Abenteuer verwandelt. Das Projekt verbindet responsives Webdesign mit einer Python-gestützten Video-Generierung, um eine immersive Lernerfahrung zu schaffen. Die narrative Rahmenhandlung („Restauration der magischen Webseite") macht das Lernen von Web-Technologien spannend und motivierend.

## 🔧 Funktionsumfang

### Webseiten
| Seite | Inhalt |
|---|---|
| **index.html** | Startseite mit Herobereich, Video & Audio, Aufgabennarrative |
| **haeuser.html** | Präsentation der vier Hogwarts-Häuser (Gryffindor, Hufflepuff, Ravenclaw, Slytherin) |
| **unterricht.html** | Fächerübersicht und Stundenplan |
| **kontakt.html** | Kontaktformular & Informationen |

### Design-Features
- Responsive Layout (mobile & desktop)
- Thematische Farbschemas pro Haus
- Magische Effekte (Animationen, Übergänge)
- Integrierte Multimedia (Video, Audio)
- Barrierefreiheit (semantisches HTML, alt-Texte)

### Python Video-Generator
`hogwarts_video.py` erstellt automatisch ein **1,5-Minuten-Präsentationsvideo**:
- Lädt Haus-Embleme und Schulfotos
- Overlaid dynamische Titel & Untertitel (PIL)
- Fade-in/Fade-out-Effekte
- Exportiert als MP4 (H.264, 1280×720 @ 24fps)

## 💡 Verwendete Konzepte

### Web-Technologien
| Konzept | Anwendung |
|---|---|
| **Semantisches HTML5** | `<header>`, `<nav>`, `<main>`, `<article>`, `<footer>` für barrierefreie Struktur |
| **CSS Grid & Flexbox** | Responsive Multi-Spalten-Layouts |
| **CSS Animationen** | Fade-in, Hover-Effekte, Text-Glows |
| **Media Queries** | Mobile-first Design für alle Bildschirmgrößen |
| **Externe Stylesheets** | Zentrale Stilverwaltung über styles.css |

### Python / Video-Generierung
| Konzept | Anwendung |
|---|---|
| **moviepy** | Video-Sequenzen zusammenfügen, Effekte |
| **Pillow (PIL)** | Text auf Bildern rendern, Layering |
| **NumPy Arrays** | Frame-Manipulationen & Alpha-Blending |
| **Funktionen & Modularität** | `lade_bild()`, `text_auf_bild()`, `erstelle_szene()` |
| **Fehlerbehandlung** | Try/Except für Font-Fallbacks |
| **Konfiguration** | Zentrale SZENEN-Liste für einfache Anpassung |

## ▶️ Ausführen

### Webseite im Browser öffnen
```bash
# Einfach index.html im Browser öffnen oder lokalen Server starten:
python -m http.server 8000
# Dann: http://localhost:8000
```

### Video generieren
```bash
# Voraussetzungen installieren:
pip install moviepy pillow numpy

# Video erstellen:
python hogwarts_video.py
# Ausgabe: hogwarts_video.mp4 (ca. 1-2 Min. Generierungszeit)
```

**Voraussetzungen:**
- Python 3.8+
- moviepy, pillow, numpy (via pip)
- FFmpeg (wird von moviepy benötigt)
- Bilderordner `images/` mit Hogwarts-Assets

## 👩‍💻 Über die Entwicklerin

Dieses Projekt zeigt meine Fähigkeit, **Web-Technologien (HTML, CSS) mit Python-Scripting zu verbinden** und dabei eine fesselnde User-Experience zu schaffen. Die Video-Generierung demonstriert:
- Automatisierung von Medienerstellung
- Bildverarbeitung & Compositing
- Fehlertolerante Code-Struktur

Das Projekt wurde entwickelt als Übungsaufgabe im **Lernfeld 10 (Benutzerinteraktion und Nutzungsorientierte Entwicklung)** der Fachinformatiker-Ausbildung.

---

*Alle Bilder und Medien sind zu Lernzwecken lizenziert.* 🪄✨
