#!/usr/bin/env python3
"""Yosemite film metadata (title, EN/ES/PT descriptions with chapters, thumbnail, meta_0_long.json, credits comment, Spotify ES title/desc). Run in /tmp/w after yo_film_build.py. env YO_IDS=p1,p2,p3 video ids; GC_FILM=Grand Canyon film id (optional)"""
import json, os, re, glob
from PIL import Image, ImageDraw, ImageFont
out = "/tmp/w/out"; FB = "/tmp/fbs"
cuts = json.load(open(f"{out}/film_cuts.json")); FILM = cuts["film"]
IDS = os.environ["YO_IDS"].split(",")
MINOR = {"of", "and", "the", "in", "on", "to", "a", "an", "at", "for", "as"}
def norm(t):
    w = t.split(); return " ".join(x if i == 0 or x.lower() not in MINOR else x.lower() for i, x in enumerate(w))
EN = {"Part 1: The Valley Ice Made": ("Parte 1: El valle que hizo el hielo", "Parte 1: O vale que o gelo fez"),
      "Part 2: John Muir and Hetch Hetchy": ("Parte 2: John Muir y Hetch Hetchy", "Parte 2: John Muir e Hetch Hetchy"),
      "Part 3: Firefall, El Capitan and the Crowds": ("Parte 3: La cascada de fuego, El Capitan y las multitudes", "Parte 3: A cascata de fogo, El Capitan e as multidões"),
      "Stone": ("La roca", "A rocha"), "Ice": ("El hielo", "O gelo"), "Ahwahnee": ("Ahwahnee", "Ahwahnee"), "March 1851": ("Marzo de 1851", "Março de 1851"),
      "The Valley Goes Public": ("El valle se vuelve público", "O vale se torna público"), "The Guardian": ("El guardián", "O guardião"), "Coming Next": ("Lo que sigue", "A seguir"),
      "A Man With a Notebook": ("Un hombre con un cuaderno", "Um homem com um caderno"), "A Man with a Notebook": ("Un hombre con un cuaderno", "Um homem com um caderno"), "The Editor": ("El editor", "O editor"), "Two Yosemites": ("Dos Yosemites", "Dois Yosemites"),
      "Hetch Hetchy": ("Hetch Hetchy", "Hetch Hetchy"), "The Service": ("El Servicio", "O Serviço"), "The Car Age": ("La era del automóvil", "A era do automóvel"),
      "The Firefall": ("La cascada de fuego", "A cascata de fogo"), "The Wall": ("El muro", "A parede"), "When the River Rose": ("Cuando el río creció", "Quando o rio subiu"),
      "Too Many?": ("¿Demasiados?", "Gente demais?"), "What Yosemite Asks": ("Lo que pide Yosemite", "O que Yosemite pede"), "Thanks for watching": ("Gracias por ver", "Obrigado por assistir")}
en = [l.strip() for l in open(f"{out}/chapters.txt", encoding="utf-8") if l.strip()]
def parse(l):
    m = re.match(r"^(\d+:\d\d(?::\d\d)?)\s+(.*)$", l); return m.group(1), m.group(2)
chs = {"en": [], "es": [], "pt": []}
for l in en:
    t, name = parse(l); pre = ""
    m = re.match(r"^(Part \d) · (.*)$", name)
    if m: pre, name = m.group(1), m.group(2)
    name = norm(name) if not name.startswith("Part ") else name
    tr = EN.get(name) or EN.get(norm(name)) or (name, name)
    if not (EN.get(name) or EN.get(norm(name))): print("NO TRANSLATION for chapter", name)
    chs["en"].append(f"{t} {(pre + ' · ') if pre else ''}{name}")
    pre_es = pre.replace("Part", "Parte") if pre else ""
    chs["es"].append(f"{t} {(pre_es + ' · ') if pre else ''}{tr[0]}"); chs["pt"].append(f"{t} {(pre_es + ' · ') if pre else ''}{tr[1]}")
open(f"{out}/chapters.txt", "w", encoding="utf-8").write("\n".join(chs["en"]) + "\n")
Y = {i + 1: f"https://youtu.be/{IDS[i]}" for i in range(3)}
TITLE = "Yosemite National Park: The Complete Story (Full Documentary)"
TITLE_ES = "Parque Nacional Yosemite: la historia completa (documental completo)"
TITLE_PT = "Parque Nacional de Yosemite: a história completa (documentário completo)"
nl = "\n"; POD = "https://podcasts.apple.com/us/podcast/americas-national-parks-the-hidden-history/id6827800067"; ESPOD = "https://podcasts.apple.com/us/podcast/parques-nacionales-de-estados-unidos-la-historia-oculta/id6827801300"
desc = f"""The complete Yosemite story in one watch: the granite and the glaciers that made the valley, the Ahwahneechee people who lived in it, the 1851 Mariposa Battalion, the 1864 Yosemite Grant, John Muir and the fight over Hetch Hetchy, and the firefall, El Capitan and the crowds of today.

CHAPTERS
{nl.join(chs['en'])}

Also available as three episodes in the playlist "America's National Parks: The Hidden History" (Part 1: {Y[1]} · Part 2: {Y[2]} · Part 3: {Y[3]}).

LISTEN AS A PODCAST
Apple Podcasts: {POD}
Spotify: https://podcasters.spotify.com/pod/show/alphadog-studio9
En español: {ESPOD}

Subtitles: English, Español, Português. Audio tracks: English, Español, Português.

SOURCES (selected): National Park Service Yosemite history, geology and visitor statistics pages; USGS, The Geologic Story of Yosemite Valley; Library of Congress; National Archives.

CREDITS: Footage and photos: National Park Service (public domain), Wikimedia Commons contributors under CC BY / CC BY-SA / CC0 (every author and license is in the pinned comment), and AlphaDog Studio's own footage from Yosemite. Narration is AI-generated (disclosed). Original ambient music.

#Yosemite #YosemiteNationalPark #NationalParks #Documentary #History"""
desc_es = f"""La historia completa de Yosemite en una sola película: el granito y los glaciares que formaron el valle, los ahwahneechee que vivieron en él, el Batallón de Mariposa de 1851, la Concesión de Yosemite de 1864, John Muir y la lucha por Hetch Hetchy, y la cascada de fuego, El Capitan y las multitudes de hoy.

CAPÍTULOS
{nl.join(chs['es'])}

También disponible en tres episodios en la lista "America's National Parks: The Hidden History" (Parte 1: {Y[1]} · Parte 2: {Y[2]} · Parte 3: {Y[3]}).

ESCÚCHALO COMO PODCAST
Apple Podcasts (en español): {ESPOD}
Suscríbete para el próximo parque.

FUENTES (selección): National Park Service (historia, geología y visitantes de Yosemite); USGS, The Geologic Story of Yosemite Valley; Library of Congress; National Archives.

CRÉDITOS: Imágenes y fotos: National Park Service (dominio público), colaboradores de Wikimedia Commons bajo CC BY / CC BY-SA / CC0, e imágenes propias de AlphaDog Studio en Yosemite. La narración es generada por IA (se informa). Música ambiental original.

#Yosemite #ParquesNacionales #Documental #Historia"""
desc_pt = f"""A história completa de Yosemite em um só filme: o granito e as geleiras que formaram o vale, os ahwahneechee que viveram nele, o Batalhão de Mariposa de 1851, a Concessão de Yosemite de 1864, John Muir e a luta por Hetch Hetchy, e a cascata de fogo, El Capitan e as multidões de hoje.

CAPÍTULOS
{nl.join(chs['pt'])}

Também disponível em três episódios na lista "America's National Parks: The Hidden History" (Parte 1: {Y[1]} · Parte 2: {Y[2]} · Parte 3: {Y[3]}).

OUÇA COMO PODCAST
Apple Podcasts (em espanhol): {ESPOD}

FONTES (seleção): National Park Service (história, geologia e visitantes de Yosemite); USGS, The Geologic Story of Yosemite Valley; Library of Congress; National Archives.

CRÉDITOS: Imagens e fotos: National Park Service (domínio público), colaboradores do Wikimedia Commons sob CC BY / CC BY-SA / CC0, e imagens próprias da AlphaDog Studio em Yosemite. A narração é gerada por IA (informado). Música ambiente original.

#Yosemite #ParquesNacionais #Documentário #História"""
open(f"{out}/desc_long.txt", "w", encoding="utf-8").write(desc)
open(f"{out}/film_title_es.txt", "w", encoding="utf-8").write(TITLE_ES); open(f"{out}/film_desc_es.txt", "w", encoding="utf-8").write(desc_es)
assert len(desc) < 4900 and len(desc_es) < 4900 and len(desc_pt) < 4900, (len(desc), len(desc_es), len(desc_pt))
seen = set(); lines = []
for i in (1, 2, 3):
    for ln in open(f"{FB}/yosemite-release/p{i}/credits_comment.txt", encoding="utf-8"):
        ln = ln.rstrip()
        if ln.startswith("•") and ln not in seen: seen.add(ln); lines.append(ln)
credits = (f'Full credits for "{TITLE}" (AlphaDog Studio, Yosemite). Licenses as published; CC BY / CC BY-SA authors credited below.\n\n'
           f"Parts: Part 1 {Y[1]} · Part 2 {Y[2]} · Part 3 {Y[3]}\n\n" + "\n".join(lines) + "\n\nNarration is AI-generated (disclosed).\n")
open(f"{out}/credits_comment.txt", "w", encoding="utf-8").write(credits); print("credit lines", len(lines), "chars", len(credits))
src = glob.glob("/tmp/thumbsrc/*")[0]; W, H = 1280, 720
b = Image.open(src).convert("RGB"); r = max(W / b.width, H / b.height); b = b.resize((int(b.width * r) + 1, int(b.height * r) + 1)); x = (b.width - W) // 2; y = (b.height - H) // 2
im = b.crop((x, y, x + W, y + H)).convert("RGBA"); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).rectangle((0, H - 260, W, H), fill=(0, 0, 0, 170))
im = Image.alpha_composite(im, ov).convert("RGB"); d = ImageDraw.Draw(im); F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def fit(t, sz, mw):
    while sz > 20 and d.textbbox((0, 0), t, font=ImageFont.truetype(F, sz))[2] > mw: sz -= 2
    return ImageFont.truetype(F, sz)
t1, t2 = "YOSEMITE: THE COMPLETE STORY", "Ice · Ahwahnee · Muir · the Wall"
d.text((60, H - 235), t1, font=fit(t1, 92, W - 120), fill=(255, 255, 255)); d.text((64, H - 110), t2, font=fit(t2, 46, W - 120), fill=(240, 190, 80))
im.save(f"{out}/thumb.jpg", quality=92)
m = {"file": "yo_film_final.mp4", "title": TITLE, "description_file": "desc_long.txt",
     "tags": ["yosemite", "yosemite national park", "yosemite documentary", "yosemite full documentary", "half dome", "el capitan", "john muir", "hetch hetchy", "ahwahnee",
              "california", "national parks", "national parks history", "documentary", "history"],
     "category": "27", "privacy": "public", "thumbnail": "thumb.jpg", "made_for_kids": False, "synthetic": False, "language": "en", "playlist_title": "America's National Parks: The Hidden History",
     "captions": [{"file": f"yo_film.{l}.srt", "language": l, "name": n} for l, n in (("en", "English"), ("es", "Español"), ("pt", "Português"))],
     "localizations": {"es": {"title": TITLE_ES, "description": desc_es}, "pt": {"title": TITLE_PT, "description": desc_pt}}}
json.dump(m, open(f"{out}/meta_0_long.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: m[k] for k in ("title", "tags")}, ensure_ascii=False)); print(desc)
