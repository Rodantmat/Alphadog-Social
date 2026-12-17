#!/usr/bin/env python3
"""Grand Canyon film metadata (title, EN/ES/PT descriptions with chapters, thumbnail, meta_0_long.json, credits comment, Spotify ES title/desc). Run in /tmp/w after gc_film_build.py."""
import json, os, re, glob
from PIL import Image, ImageDraw, ImageFont
out = "/tmp/w/out"; FB = "/tmp/fbs"
cuts = json.load(open(f"{out}/film_cuts.json")); FILM = cuts["film"]
IDS = ("scoizFsVLp8", "tVb-NHcaKPk", "rM0Lx2rsEOA"); ZION = "ugASzW14E9s"
MINOR = {"of", "and", "the", "in", "on", "to", "a", "an", "at", "for", "as"}
def norm(t):
    w = t.split(); return " ".join(x if i == 0 or x.lower() not in MINOR else x.lower() for i, x in enumerate(w))
en = [l.strip() for l in open(f"{out}/chapters.txt", encoding="utf-8") if l.strip()]
def parse(l):
    m = re.match(r"^(\d+:\d\d(?::\d\d)?)\s+(.*)$", l); return m.group(1), m.group(2)
EN = {"Part 1: Ten Men, Four Boats": ("Parte 1: Diez hombres, cuatro botes", "Parte 1: Dez homens, quatro barcos"),
      "Part 2: The People Who Were Already Home": ("Parte 2: Los que ya estaban en casa", "Parte 2: Os que já estavam em casa"),
      "Part 3: Two Airliners and Leave It As It Is": ("Parte 3: Dos aviones y \"déjenlo como está\"", "Parte 3: Dois aviões e \"deixe como está\""),
      "The Scale of It": ("La escala del cañón", "A escala do cânion"), "The Rock and the Missing Time": ("La roca y el tiempo perdido", "A rocha e o tempo perdido"),
      "The River": ("El río", "O rio"), "Powell, 1869": ("Powell, 1869", "Powell, 1869"), "Separation Rapid": ("El rápido de la Separación", "A corredeira da Separação"),
      "What the River Left": ("Lo que dejó el río", "O que o rio deixou"), "The First People": ("Los primeros pueblos", "Os primeiros povos"),
      "The Havasupai": ("Los havasupai", "Os havasupai"), "The Train": ("El tren", "O trem"), "The Builder and the Photographers": ("El constructor y los fotógrafos", "O construtor e os fotógrafos"),
      "The Land Back": ("La devolución de la tierra", "A devolução da terra"), "The Sky": ("El cielo", "O céu"), "The Dam": ("La represa", "A represa"),
      "The Last Wild Things": ("Lo último que sigue salvaje", "O que ainda é selvagem"), "The Uranium Fight": ("La pelea por el uranio", "A briga pelo urânio"),
      "The Canyon Today": ("El cañón hoy", "O cânion hoje"), "Leave It as It Is": ("Déjenlo como está", "Deixe como está"), "Thanks for watching": ("Gracias por ver", "Obrigado por assistir")}
chs = {"en": [], "es": [], "pt": []}
for l in en:
    t, name = parse(l); pre = ""
    m = re.match(r"^(Part \d) · (.*)$", name)
    if m: pre, name = m.group(1), m.group(2)
    name = norm(name) if not name.startswith("Part ") else name
    key = name; tr = EN.get(key) or EN.get(norm(key)) or (key, key)
    if not EN.get(key) and not EN.get(norm(key)): print("NO TRANSLATION for chapter", key)
    chs["en"].append(f"{t} {(pre + ' · ') if pre else ''}{name}")
    pre_es = pre.replace("Part", "Parte") if pre else ""; pre_pt = pre_es
    chs["es"].append(f"{t} {(pre_es + ' · ') if pre else ''}{tr[0]}"); chs["pt"].append(f"{t} {(pre_pt + ' · ') if pre else ''}{tr[1]}")
open(f"{out}/chapters.txt", "w", encoding="utf-8").write("\n".join(chs["en"]) + "\n")
Y = {i + 1: f"https://youtu.be/{IDS[i]}" for i in range(3)}
TITLE = "Grand Canyon National Park: The Complete Story (Full Documentary)"
TITLE_ES = "Parque Nacional del Gran Cañón: la historia completa (documental completo)"
TITLE_PT = "Parque Nacional do Grand Canyon: a história completa (documentário completo)"
nl = "\n"
desc = f"""The complete Grand Canyon story in one watch: ten men and four boats pushed into the unknown in 1869, the people who were already home and the railroad that followed, and the 1956 sky collision, the dam on the river and the fight to leave the canyon as it is.

CHAPTERS
{nl.join(chs['en'])}

Also available as three episodes in the playlist "America's National Parks: The Hidden History" (Part 1: {Y[1]} · Part 2: {Y[2]} · Part 3: {Y[3]}).

LISTEN AS A PODCAST
Apple Podcasts: https://podcasts.apple.com/us/podcast/americas-national-parks-the-hidden-history/id6827800067
Spotify: https://podcasters.spotify.com/pod/show/alphadog-studio9
En español: https://podcasts.apple.com/us/podcast/parques-nacionales-de-estados-unidos-la-historia-oculta/id6827801300

Subtitles: English, Español, Português. Audio tracks: English, Español, Português.

SAFETY: The Grand Canyon's heat, drop-offs and flash floods are real hazards. Carry water, stay on trails and follow park guidance before you go.

SOURCES (selected): National Park Service Grand Canyon history, geology and visitor statistics pages; USGS Circular 1475; Grand Canyon National Park History Collection; Library of Congress; Havasupai Tribe.

CREDITS: Footage and photos: National Park Service (public domain), Wikimedia Commons contributors under CC BY / CC BY-SA / CC0 (every author and license is in the pinned comment), and AlphaDog Studio's own footage from the Grand Canyon. Narration is AI-generated (disclosed). Original ambient music.

#GrandCanyon #GrandCanyonNationalPark #NationalParks #Documentary #History"""
desc_es = f"""La historia completa del Gran Cañón en una sola película: diez hombres y cuatro botes que se internaron en lo desconocido en 1869, los pueblos que ya vivían aquí y el ferrocarril que llegó después, y la colisión de 1956 en el cielo, la represa sobre el río y la lucha por dejar el cañón como está.

CAPÍTULOS
{nl.join(chs['es'])}

También disponible en tres episodios en la lista "America's National Parks: The Hidden History" (Parte 1: {Y[1]} · Parte 2: {Y[2]} · Parte 3: {Y[3]}).

ESCÚCHALO COMO PODCAST
Apple Podcasts (en español): https://podcasts.apple.com/us/podcast/parques-nacionales-de-estados-unidos-la-historia-oculta/id6827801300
Suscríbete para el próximo parque.

SEGURIDAD: El calor, los precipicios y las crecidas repentinas del Gran Cañón son riesgos reales. Lleva agua, quédate en los senderos y sigue las indicaciones del parque.

FUENTES (selección): National Park Service (historia, geología y visitantes del Gran Cañón); USGS Circular 1475; Grand Canyon National Park History Collection; Library of Congress; Tribu Havasupai.

CRÉDITOS: Imágenes y fotos: National Park Service (dominio público), colaboradores de Wikimedia Commons bajo CC BY / CC BY-SA / CC0, e imágenes propias de AlphaDog Studio en el Gran Cañón. La narración es generada por IA (declarada). Música ambiental original."""
desc_pt = f"""A história completa do Grand Canyon em um só filme: dez homens e quatro barcos que entraram no desconhecido em 1869, os povos que já viviam aqui e a ferrovia que veio depois, e a colisão de 1956 no céu, a represa no rio e a luta para deixar o cânion como está.

CAPÍTULOS
{nl.join(chs['pt'])}

Também disponível em três episódios na lista "America's National Parks: The Hidden History" (Parte 1: {Y[1]} · Parte 2: {Y[2]} · Parte 3: {Y[3]}).

OUÇA COMO PODCAST
Apple Podcasts (em espanhol): https://podcasts.apple.com/us/podcast/parques-nacionales-de-estados-unidos-la-historia-oculta/id6827801300

SEGURANÇA: O calor, os precipícios e as enchentes repentinas do Grand Canyon são riscos reais. Leve água, fique nas trilhas e siga as orientações do parque.

FONTES (seleção): National Park Service (história, geologia e visitantes do Grand Canyon); USGS Circular 1475; Grand Canyon National Park History Collection; Library of Congress; Tribo Havasupai.

CRÉDITOS: Imagens e fotos: National Park Service (domínio público), colaboradores do Wikimedia Commons sob CC BY / CC BY-SA / CC0, e imagens próprias da AlphaDog Studio no Grand Canyon. A narração é gerada por IA (divulgada). Música ambiente original."""
open(f"{out}/desc_long.txt", "w", encoding="utf-8").write(desc)
open(f"{out}/film_title_es.txt", "w", encoding="utf-8").write(TITLE_ES); open(f"{out}/film_desc_es.txt", "w", encoding="utf-8").write(desc_es)
assert len(desc) < 4900 and len(desc_es) < 4900 and len(desc_pt) < 4900, (len(desc), len(desc_es), len(desc_pt))
# credits comment = union of the three parts' credit lines (deduplicated, order kept)
seen = set(); lines = []
for i in (1, 2, 3):
    for ln in open(f"{FB}/grandcanyon-release/p{i}/credits_comment.txt", encoding="utf-8"):
        ln = ln.rstrip()
        if ln.startswith("•") and ln not in seen: seen.add(ln); lines.append(ln)
credits = (f'Full credits for "{TITLE}" (AlphaDog Studio, Grand Canyon). Licenses as published; CC BY / CC BY-SA authors credited below.\n\n'
           f"Parts: Part 1 {Y[1]} · Part 2 {Y[2]} · Part 3 {Y[3]}\n\n" + "\n".join(lines) + "\n\nNarration is AI-generated (disclosed).\n")
open(f"{out}/credits_comment.txt", "w", encoding="utf-8").write(credits); print("credit lines", len(lines), "chars", len(credits))
# thumbnail: same family as the part thumbs (bottom band, white headline + gold subline) on the Part 1 hero image
src = glob.glob("/tmp/thumbsrc/*")[0]; W, H = 1280, 720
b = Image.open(src).convert("RGB"); r = max(W / b.width, H / b.height); b = b.resize((int(b.width * r) + 1, int(b.height * r) + 1)); x = (b.width - W) // 2; y = (b.height - H) // 2
im = b.crop((x, y, x + W, y + H)).convert("RGBA"); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).rectangle((0, H - 260, W, H), fill=(0, 0, 0, 170))
im = Image.alpha_composite(im, ov).convert("RGB"); d = ImageDraw.Draw(im); F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def fit(t, sz, mw):
    while sz > 20 and d.textbbox((0, 0), t, font=ImageFont.truetype(F, sz))[2] > mw: sz -= 2
    return ImageFont.truetype(F, sz)
t1, t2 = "GRAND CANYON: THE COMPLETE STORY", "Ten men · a people at home · leave it as it is"
d.text((60, H - 235), t1, font=fit(t1, 92, W - 120), fill=(255, 255, 255)); d.text((64, H - 110), t2, font=fit(t2, 46, W - 120), fill=(240, 190, 80))
im.save(f"{out}/thumb.jpg", quality=92)
m = {"file": "gc_film_final.mp4", "title": TITLE, "description_file": "desc_long.txt",
     "tags": ["grand canyon", "grand canyon national park", "grand canyon documentary", "grand canyon full documentary", "colorado river", "john wesley powell", "havasupai",
              "glen canyon dam", "arizona", "national parks", "national parks history", "documentary", "history"],
     "category": "27", "privacy": "public", "thumbnail": "thumb.jpg", "made_for_kids": False, "synthetic": False, "language": "en", "playlist_title": "America's National Parks: The Hidden History",
     "captions": [{"file": f"gc_film.{l}.srt", "language": l, "name": n} for l, n in (("en", "English"), ("es", "Español"), ("pt", "Português"))],
     "localizations": {"es": {"title": TITLE_ES, "description": desc_es}, "pt": {"title": TITLE_PT, "description": desc_pt}},
     "comment_file": None}
m.pop("comment_file")
json.dump(m, open(f"{out}/meta_0_long.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: m[k] for k in ("title", "tags")}, ensure_ascii=False)); print(desc)
