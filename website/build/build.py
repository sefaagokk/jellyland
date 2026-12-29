"""Jellyland website: python website/build/build.py  ->  website/public/*.html
Every page comes from this file, so change texts here and not in the HTML. Pictures are real frames of the game."""
import hashlib, html, json
from pathlib import Path

PUB = Path(__file__).resolve().parents[1] / "public"
SITE = "https://jellyland.web.app"
MAIL = "destek.jellyland@gmail.com"
UPDATED = {"tr": "29 Aralık 2026", "en": "29 December 2026"}

# page: (Turkish address, English address)
PAGES = {"home": ("/tr", "/"), "support": ("/tr/destek", "/support"), "privacy": ("/tr/gizlilik", "/privacy"),
         "terms": ("/tr/kosullar", "/terms"), "delete": ("/tr/hesap-silme", "/delete-account")}

def url(page, lang): return PAGES[page][0 if lang == "tr" else 1]
def anchor(lang, key): return ("/tr#" if lang == "tr" else "/#") + key
def ver(path): return f"{path}?v={hashlib.md5((PUB / path.lstrip('/')).read_bytes()).hexdigest()[:8]}"
def img(name, alt="", w=540, h=960, lazy=True, cls=""):
    return f'<img src="{ver(f"/img/{name}")}" alt="{html.escape(alt)}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""}{f" class={cls}" if cls else ""}>'
def mail(text=MAIL, subject=""): return f'<a href="mailto:{MAIL}{"?subject=" + subject if subject else ""}">{text}</a>'

T = {
    "tr": {
        "title": "Jellyland: Kaydır, eşleştir, patlat!",
        "desc": "Jöleleri kaydır, aynı renkleri buluştur ve patlat. Rengârenk bölgelerde geçen, süre baskısı olmayan tatlı bir bulmaca. Yakında Android ve iOS'ta.",
        "skip": "İçeriğe geç", "menu": "Menü",
        "nav": [("game", "Oyun"), ("lands", "Bölgeler"), ("rules", "Sürprizler"), ("stars", "Yıldızlar"), ("jokers", "Jokerler"), ("privacy", "Gizlilik")],
        "tag": "Kaydır, eşleştir, <span>patlat!</span>",
        "lead": "Aynı renkte iki jöleyi buluştur, ikisi birden patlasın. Öğrenmesi bir dakika, her bölgede yeniden düşündüren tatlı bir bulmaca.",
        "launch": "Yakında Android ve iOS'ta", "soon": "Yakında",
        "game_k": "Oyun", "game_h": "Bir jöle, bir hamle, bir patlama",
        "game_p": "Jöleler buzda kayar gibi gider ve önlerine bir şey çıkana kadar durmaz. Doğru yönü bul, aynı renkleri çarpıştır, tahtayı temizle.",
        "steps": [("Kaydır", "Bir jöleyi parmağınla it. Bir engele ya da başka bir jöleye kadar kayar."),
                  ("Eşleştir", "Aynı renkte iki jöle buluşunca birlikte patlar."),
                  ("Temizle", "Hamlen bitmeden tahtadaki bütün jöleleri patlat.")],
        "play_alt": "Arı Kovanı Çayırı'ndan bir bölüm",
        "lands_k": "Bölgeler", "lands_h": "Rengârenk bölgeler",
        "lands_p": "Yolculuk Çilek Bahçesi'nde başlıyor. Her bölgenin kendi rengi, kendi manzarası ve kendi sürprizi var. Harita güncellemelerle büyümeye devam edecek.",
        "rules_k": "Sürprizler", "rules_h": "Her bölgede yeni bir kural",
        "rules_p": "Tam alıştım derken oyun değişir. Her bölge kendi sürprizini getirir ve onu sana oynarken öğretir.",
        "stars_k": "Yıldızlar", "stars_h": "Az hamle, çok yıldız",
        "stars_p": "Süre yok, istediğin kadar düşün. Yıldızını, bölümü bitirdiğinde kalan hamlen belirler.",
        "left": "hamle kaldı", "peak_h": "Bölge Zirvesi",
        "peak_p": "Her bölgenin son bölümü o bölgenin zirvesidir. Zirveyi açmak için bölgede topladığın yıldızlar gerekir. Zirvede 1 hamlen kalırsa da üç yıldız alırsın. Zirveyi geçince yeni bölge açılır.",
        "win_alt": "Üç yıldızla biten bir bölüm",
        "jokers_k": "Jokerler", "jokers_h": "Takıldığında yanında",
        "jokers_p": "Jokerler yolculuk boyunca birer birer açılır. Her 5. bölümü üç yıldızla bitirince yenisini kazanırsın.",
        "jokers": [("undo", "Geri Al", "Son hamleni geri alır.", "Baştan açık"), ("hammer", "Çekiç", "Yolunu kapatan bir engeli kırar.", "10. bölüm"),
                   ("swap", "Değiştir", "İki jölenin yerini değiştirir.", "25. bölüm"), ("magnet", "Mıknatıs", "Bir jöleyi eşine çekip patlatır.", "50. bölüm")],
        "jokers_alt": "Yıldız Gözlemevi'nden bir bölüm, altta jokerler",
        "facts": ["Ücretsiz oynanır", "İnternet olmadan da çalışır", "Süre baskısı yok", "10 dil", "Hesap açmak gerekmez", "İstersen Google ile ilerlemeni sakla"],
        "facts_note": "Oyunda reklam ve isteğe bağlı satın alımlar bulunur. Tek seferlik bir ödemeyle banner ve tam ekran reklamlar kaldırılabilir.",
        "priv_k": "Gizlilik", "priv_h": "Gizliliğin ve hesabın", "priv_p": "Verilerin ve hesabınla ilgili her şey tek yerde.",
        "cards": [("privacy", "Gizlilik Politikası", "Hangi bilgileri neden kullandığımız."), ("terms", "Kullanım Koşulları", "Jellyland'i oynamanın kuralları."),
                  ("delete", "Hesap silme", "Hesabını ve buluttaki ilerlemeni sil."), ("support", "Destek", "Bir sorun mu var? Bize yaz.")],
        "rights": "© 2026 Sefa Gök. Tüm hakları saklıdır. Google Play, Google LLC'nin; App Store, Apple Inc.'in ticari markasıdır.",
        "nf_h": "Bu sayfa patlamış!", "nf_p": "Aradığın sayfa burada yok.", "nf_b": "Ana sayfaya dön",
    },
    "en": {
        "title": "Jellyland: Slide, match, pop!",
        "desc": "Slide the jellies, match their colors and pop them. A sweet puzzle across colorful lands, with no timer. Coming soon to Android and iOS.",
        "skip": "Skip to content", "menu": "Menu",
        "nav": [("game", "Game"), ("lands", "Lands"), ("rules", "Twists"), ("stars", "Stars"), ("jokers", "Jokers"), ("privacy", "Privacy")],
        "tag": "Slide, match, <span>pop!</span>",
        "lead": "Bump two jellies of the same color together and pop them both. A sweet puzzle that takes a minute to learn and makes you think again in every land.",
        "launch": "Coming soon to Android and iOS", "soon": "Coming soon",
        "game_k": "The game", "game_h": "One jelly, one move, one pop",
        "game_p": "Jellies glide as if they were on ice and only stop when something is in the way. Find the right direction, bump the matching colors and clear the board.",
        "steps": [("Slide", "Push a jelly with your finger. It glides until it meets an obstacle or another jelly."),
                  ("Match", "Two jellies of the same color pop together when they meet."),
                  ("Clear", "Pop every jelly on the board before you run out of moves.")],
        "play_alt": "A level in Beehive Meadow",
        "lands_k": "Lands", "lands_h": "Colorful lands",
        "lands_p": "The journey starts in the Strawberry Garden. Every land has its own color, its own scenery and its own twist. The map will keep growing with updates.",
        "rules_k": "Twists", "rules_h": "A new rule in every land",
        "rules_p": "Just when you get used to it, the game changes. Every land brings its own surprise and teaches it while you play.",
        "stars_k": "Stars", "stars_h": "Fewer moves, more stars",
        "stars_p": "There is no timer, so think as long as you like. The moves you have left at the end decide your stars.",
        "left": "moves left", "peak_h": "Zone Peak",
        "peak_p": "The last level of every land is its peak. The stars you collect in the land open it. At a peak, one move left is enough for three stars. Passing it opens the next land.",
        "win_alt": "A level finished with three stars",
        "jokers_k": "Jokers", "jokers_h": "There when you are stuck",
        "jokers_p": "Jokers open one by one along the way. Finish every 5th level with three stars to earn another one.",
        "jokers": [("undo", "Undo", "Takes back your last move.", "From the start"), ("hammer", "Hammer", "Breaks an obstacle in your way.", "Level 10"),
                   ("swap", "Swap", "Swaps the places of two jellies.", "Level 25"), ("magnet", "Magnet", "Pulls a jelly to its match and pops them.", "Level 50")],
        "jokers_alt": "A level in Star Observatory with the jokers below the board",
        "facts": ["Free to play", "Works without internet", "No timer", "10 languages", "No account needed", "Keep your progress with Google if you like"],
        "facts_note": "The game contains ads and optional purchases. A one-time purchase removes banner and full-screen ads.",
        "priv_k": "Privacy", "priv_h": "Your privacy and account", "priv_p": "Everything about your data and account in one place.",
        "cards": [("privacy", "Privacy Policy", "What information we use and why."), ("terms", "Terms of Use", "The rules of playing Jellyland."),
                  ("delete", "Delete account", "Remove your account and cloud progress."), ("support", "Support", "Something wrong? Write to us.")],
        "rights": "© 2026 Sefa Gök. All rights reserved. Google Play is a trademark of Google LLC. App Store is a trademark of Apple Inc.",
        "nf_h": "This page popped!", "nf_p": "The page you are looking for is not here.", "nf_b": "Back to the home page",
    },
}

LANDS = [  # Turkish name, English name, colour, Turkish rule, English rule
    ("Çilek Bahçesi", "Strawberry Garden", "#FF4F86", "Marshmallow duvarlar jöleyi durdurur, gofretler bir çarpmada kırılır.", "Marshmallow walls stop a jelly, wafers break after one bump."),
    ("Arı Kovanı Çayırı", "Beehive Meadow", "#FFB814", "Yapışkan bal, üzerinden geçen jöleyi tam orada durdurur.", "Sticky honey stops a jelly right where it is."),
    ("Kakao Ormanı", "Cocoa Forest", "#AB683E", "Çift katlı gofret iki darbede kırılır.", "Double wafers need two bumps to break."),
    ("Buzul Fiyordu", "Glacier Fjord", "#3AA2F5", "Donmuş jöle kayamaz, eşini ona götürmen gerekir.", "A frozen jelly cannot move. Bring its match to it."),
    ("Yıldız Gözlemevi", "Star Observatory", "#7F52F2", "Geçide giren jöle öteki geçitten çıkar.", "A jelly that enters a portal comes out of the other one."),
    ("Kızıl Fener Tapınağı", "Red Lantern Temple", "#E2352E", "Altın düğmenin üzerinden geç, kapılar açılsın.", "Slide over the golden button to open the gates."),
    ("Kırmızı Elma Bahçesi", "Red Apple Orchard", "#EA3A32", "Elma kasasını kaydır, kendine bir durak yap.", "Slide the apple crate and use it as a stop."),
    ("Güneşli Narenciye Koyu", "Sunny Citrus Cove", "#FF8622", "Nektar havuzu, içinden geçen jöleyi kendi rengine boyar.", "A nectar pool paints a passing jelly in its own color."),
    ("Tropik Ananas Adası", "Pineapple Island", "#E8B400", "Sayaçlı mühür, yeterince çift patlayınca açılır.", "A countdown seal opens after enough pairs pop."),
    ("Bambu Vadisi", "Bamboo Valley", "#50C04C", "Bambu köprüden yalnızca bir kez geçilir.", "A bamboo bridge can be crossed only once."),
    ("Zümrüt Nilüfer Gölü", "Emerald Lotus Lake", "#20BFAC", "İkiz jöleler hep aynı anda, aynı yöne kayar.", "Twin jellies always slide together, the same way."),
    ("Manyetik Resif Koyu", "Magnetic Reef Bay", "#14B6DE", "Mıknatıs kayası yanından geçen jöleyi tutar.", "A magnet rock catches a jelly that passes by."),
    ("Fırtına Burnu", "Storm Cape", "#6672F2", "Elektriklenen jöle, çarptığını ileri fırlatır.", "A charged jelly launches whatever it bumps into."),
    ("Ametist Kristal Mağarası", "Amethyst Crystal Cave", "#AA52F0", "Hayalet jöle ilk duvarın içinden geçer.", "A ghost jelly floats through the first wall."),
    ("Ejder Meyvesi Ormanı", "Dragon Fruit Forest", "#EE409E", "Alev alan jöle ilk duvarı eritir.", "A flaming jelly melts the first wall."),
    ("Şeftali Kemer Bahçesi", "Peach Arch Garden", "#FF966A", "Bahçe kemerinden yalnızca açık yönünden geçilir.", "A garden arch lets jellies through one way only."),
    ("Kehribar Saat Kenti", "Amber Clock City", "#E2962C", "Takas çarkları iki jölenin yerini değiştirir.", "Swap gears trade the places of two jellies."),
    ("Vanilya Bulut Krallığı", "Vanilla Cloud Kingdom", "#92ABDA", "Ağır bulut her çarpmada bir kare ilerler.", "A heavy cloud moves one square with each bump."),
    ("Kuzey Işıkları Zirvesi", "Northern Lights Peak", "#2EC89B", "Aurora çanı öteki jöleleri de bir kare kaydırır.", "An aurora bell nudges every other jelly one square."),
    ("Gökkuşağı Taç Zirvesi", "Rainbow Crown Peak", "#905EF5", "Gökkuşağı jölesi her renkle eşleşir.", "A rainbow jelly matches every color."),
]
SHOWN = [1, 5, 9, 12, 18, 20]

PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 2.6v18.8c0 .5.6.8 1 .5l15.6-9.1c.5-.3.5-1 0-1.3L5 2.1c-.4-.3-1 0-1 .5z"/></svg>'
APPLE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.7 12.7c0-2.3 1.9-3.4 2-3.5-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.1-2.8.9-3.5.9s-1.9-.9-3.1-.8c-1.6 0-3 .9-3.9 2.3-1.700 2.900-.4 7.200 1.200 9.500.8 1.100 1.700 2.400 3 2.400 1.200 0 1.600-.8 3.100-.8 1.400 0 1.800.8 3.100.7 1.300 0 2.100-1.100 2.900-2.300.9-1.300 1.300-2.600 1.300-2.600s-2.700-1-2.700-4zM14.400 5.900c.7-.8 1.100-1.900 1-3-.9 0-2.100.6-2.800 1.400-.6.7-1.200 1.800-1 2.900 1.100.1 2.100-.5 2.800-1.300z"/></svg>'
STAR = '<svg viewBox="0 0 24 24" class="{}" aria-hidden="true"><path d="M12 2.300l2.900 6 6.600.9-4.800 4.600 1.200 6.500-5.900-3.100-5.900 3.100 1.200-6.500L2.500 9.200l6.600-.9z"/></svg>'
ICON = {"privacy": '<rect x="5" y="10.500" width="14" height="10" rx="3"/><path d="M8 10.500V8a4 4 0 0 1 8 0v2.500"/>', "terms": '<rect x="5" y="3" width="14" height="18" rx="3"/><path d="M9 8h6M9 12h6M9 16h3"/>',
        "delete": '<path d="M4.500 7h15M9.500 7V4.500h5V7M6.500 7l1 13h9l1-13"/>', "support": '<rect x="3" y="5.500" width="18" height="13" rx="3"/><path d="M4 7.500l8 6 8-6"/>'}

def shell(page, lang, title, desc, body, index=True):
    t, other = T[lang], "en" if lang == "tr" else "tr"
    here = SITE + url(page, lang)
    nav = "".join(f'<a href="{anchor(lang, k)}">{n}</a>' for k, n in t["nav"])
    links = "".join(f'<li><a href="{url(k, lang)}">{n}</a></li>' for k, n, _ in t["cards"])
    swap = f'<a href="{url(page, other)}" hreflang="{other}" lang="{other}">{other.upper()}</a>'
    now = f'<span aria-current="true">{lang.upper()}</span>'
    ld = ""
    if page == "home":
        ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "MobileApplication", "name": "Jellyland", "operatingSystem": "Android, iOS",
            "applicationCategory": "GameApplication", "description": t["desc"], "image": SITE + "/img/icon-512.png", "author": {"@type": "Person", "name": "Sefa Gök"}}, ensure_ascii=False) + "</script>\n"
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{f'<link rel="canonical" href="{here}">' if index else '<meta name="robots" content="noindex">'}
{"".join(f'<link rel="alternate" hreflang="{h}" href="{SITE}{url(page, la)}">' for h, la in (("en", "en"), ("tr", "tr"), ("x-default", "en"))) if index else ""}
<meta name="theme-color" content="#FFD3E2">
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="64x64" href="/img/favicon-64.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Jellyland">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{here}">
<meta property="og:image" content="{SITE}/img/og.png">
<meta property="og:image:width" content="1024"><meta property="og:image:height" content="500">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/fredoka.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{ver('/css/site.css')}">
{ld}</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<header class="top"><div class="wrap">
<a class="brand" href="{url('home', lang)}">{img('icon-192.png', '', 42, 42, False)}Jellyland</a>
<nav class="nav" aria-label="{t['menu']}">{nav}</nav>
<div class="lang">{now + swap if lang == "en" else swap + now}</div>
<details class="mnav"><summary aria-label="{t['menu']}"><span></span><span></span><span></span></summary><nav aria-label="{t['menu']}">{nav}</nav></details>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<div class="fb">{img('icon-192.png', '', 40, 40)}Jellyland</div>
<ul class="links">{links}<li>{mail()}</li></ul>
<p class="small">{t["rights"]}</p>
</div></footer>
<script>document.addEventListener("click",function(e){{var d=document.querySelector(".mnav");if(d.open&&(e.target.closest(".mnav nav a")||!e.target.closest(".mnav")))d.open=false}})</script>
</body>
</html>
"""

def head(k, h, p): return f'<div class="center"><span class="kicker">{k}</span><h2>{h}</h2><p class="sub">{p}</p></div>'

def home(lang):
    t, i = T[lang], 0 if lang == "tr" else 1
    store = lambda svg, name: f'<span class="store">{svg}<span><small>{t["soon"]}</small>{name}</span></span>'
    steps = "".join(f'<li><b>{n}</b><div><h3>{a}</h3><p>{b}</p></div></li>' for n, (a, b) in enumerate(t["steps"], 1))
    lands = "".join(f'<figure><div class="phone" style="--c:{LANDS[n - 1][2]}">{img(f"land-{n}-{lang}.webp", LANDS[n - 1][i])}</div><figcaption>{LANDS[n - 1][i]}</figcaption></figure>' for n in SHOWN)
    rules = "".join(f'<li style="--c:{L[2]}">{img(f"jelly-{n}.webp", "", 320, 320)}<div><h3>{L[i]}</h3><p>{L[3 + i]}</p></div></li>' for n, L in enumerate(LANDS, 1))
    rows = "".join(f'<li><span><b>{left}</b> {t["left"]}</span><i>{"".join(STAR.format("on" if s <= left else "off") for s in range(3))}</i></li>' for left in (2, 1, 0))
    jokers = "".join(f'<li>{img(f"joker-{k}.webp", "", 320, 320)}<div><h3>{n}</h3><p>{d}</p><small>{o}</small></div></li>' for k, n, d, o in t["jokers"])
    facts = "".join(f"<li>{f}</li>" for f in t["facts"])
    cards = "".join(f'<a href="{url(k, lang)}"><svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg><h3>{n}</h3><p>{d}</p></a>' for k, n, d in t["cards"])
    return shell("home", lang, t["title"], t["desc"], f"""<section class="hero"><i class="cloud c1"></i><i class="cloud c2"></i><i class="cloud c3"></i>
<div class="wrap">
<div class="hero-text">
<h1>{img('logo.webp', 'Jellyland', 1000, 584, False)}</h1>
<p class="tag">{t["tag"]}</p>
<p class="lead">{t["lead"]}</p>
<p class="launch">{t["launch"]}</p>
<div class="stores">{store(PLAY, "Google Play")}{store(APPLE, "App Store")}</div>
</div>
<div class="hero-phone"><div class="phone">{img(f'map-{lang}.webp', '', 540, 960, False)}</div>{img('jelly-11.webp', '', 320, 320, False, 'j1')}{img('jelly-5.webp', '', 320, 320, False, 'j2')}</div>
</div>
<svg class="hills" viewBox="0 0 1440 170" preserveAspectRatio="none" aria-hidden="true"><path fill="#FFB9D5" d="M0 70C260 0 480 120 760 64s470-60 680 6v100H0z"/><path fill="#FFF7EE" d="M0 128c300-60 520 40 800 4s430-40 640 6v32H0z"/></svg></section>

<section class="cream" id="game"><div class="wrap split">
<div><span class="kicker">{t["game_k"]}</span><h2>{t["game_h"]}</h2><p class="sub">{t["game_p"]}</p><ol class="steps">{steps}</ol></div>
<div class="phone tilt" style="--c:#FFB814">{img(f'play-{lang}.webp', t["play_alt"])}</div>
</div></section>

<section class="sky" id="lands"><div class="wrap">{head(t["lands_k"], t["lands_h"], t["lands_p"])}
<div class="lands" tabindex="0" role="group" aria-label="{t['lands_k']}">{lands}</div>
</div></section>

<section class="cream" id="rules"><div class="wrap">{head(t["rules_k"], t["rules_h"], t["rules_p"])}
<ul class="rules">{rules}</ul>
</div></section>

<section class="pink" id="stars"><div class="wrap split rev">
<div class="phone tilt" style="--c:#FF4F86">{img(f'win-{lang}.webp', t["win_alt"])}</div>
<div><span class="kicker">{t["stars_k"]}</span><h2>{t["stars_h"]}</h2><p class="sub">{t["stars_p"]}</p><ul class="starrows">{rows}</ul>
<h3 class="peak">{t["peak_h"]}</h3><p>{t["peak_p"]}</p></div>
</div></section>

<section class="night" id="jokers"><div class="wrap split">
<div><span class="kicker">{t["jokers_k"]}</span><h2>{t["jokers_h"]}</h2><p class="sub">{t["jokers_p"]}</p><ul class="jokers">{jokers}</ul></div>
<div class="phone tilt" style="--c:#7F52F2">{img(f'jokers-{lang}.webp', t["jokers_alt"])}</div>
</div></section>

<section class="cream" id="privacy"><div class="wrap">
<ul class="facts">{facts}</ul><p class="note">{t["facts_note"]}</p>
{head(t["priv_k"], t["priv_h"], t["priv_p"])}
<div class="cards">{cards}</div>
</div></section>""")

def doc(page, lang, title, intro, body):
    return shell(page, lang, f"{title} | Jellyland", intro, f'<div class="page-head"><div class="wrap"><h1>{title}</h1><p>{intro}</p></div></div>\n<div class="doc"><div class="wrap">\n{body}\n</div></div>')

GOOGLE = "https://policies.google.com/technologies/partner-sites"
DOCS = {
    ("support", "tr"): ("Destek", "Bir sorun mu var, yoksa bir fikrin mi? Yazmaktan çekinme.", f"""
<h2>Bize yaz</h2><p>{mail()} adresine e-posta gönderebilirsin. Oyunda <b>Ayarlar › Bize Ulaşın</b> düğmesi de aynı adresi açar.</p>
<p>Bir hata bildiriyorsan telefonunun modelini, bölüm numarasını ve ne olduğunu kısaca yaz.</p><p><a class="btn" href="mailto:{MAIL}?subject=Jellyland">E-posta gönder</a></p>
<h2>Sık sorulanlar</h2>
<h3>Canlarım ne zaman dolar?</h3><p>En fazla 5 canın olur. Eksik canlar 15 dakikada bir birer birer dolar.</p>
<h3>Bölümden çıkarsam canım gider mi?</h3><p>Hamle yaptıysan ya da joker kullandıysan 1 can gider. Henüz hiçbir şey yapmadıysan canın eksilmez.</p>
<h3>Telefon değiştirirsem ilerlemem kaybolur mu?</h3><p>Ayarlar'dan Google hesabını (iPhone'da Apple hesabını da) bağlarsan bitirdiğin bölümler ve yıldızların yeni telefonunda geri gelir. Canlar ve jokerler telefonda kalır.</p>
<h3>Bölge zirvesi neden kilitli?</h3><p>Zirveyi açmak için o bölgenin bölümlerinden yeterince yıldız toplaman gerekir. Eski bölümleri daha az hamleyle bitirerek yıldızlarını artırabilirsin.</p>
<h3>Bir satın alımla ilgili sorun yaşıyorum.</h3><p>Bize sipariş numaranla birlikte yaz. Para iadelerini Google Play ve App Store yürütür.</p>"""),
    ("support", "en"): ("Support", "Something wrong, or an idea to share? Feel free to write.", f"""
<h2>Write to us</h2><p>Send an email to {mail()}. <b>Settings › Contact Us</b> in the game opens the same address.</p>
<p>If you are reporting a bug, please include your phone model, the level number and a short description of what happened.</p><p><a class="btn" href="mailto:{MAIL}?subject=Jellyland">Send an email</a></p>
<h2>Common questions</h2>
<h3>When do my lives refill?</h3><p>You can have up to 5 lives. Missing lives come back one by one, every 15 minutes.</p>
<h3>Do I lose a life if I leave a level?</h3><p>You lose one life if you have made a move or used a joker. If you have not done anything yet, you keep it.</p>
<h3>Will I lose my progress on a new phone?</h3><p>If you link your Google account (or your Apple account on iPhone) in Settings, your finished levels and stars come back on the new phone. Lives and jokers stay on the old one.</p>
<h3>Why is a zone peak locked?</h3><p>You need enough stars from the levels of that land. Finish earlier levels in fewer moves to get more stars.</p>
<h3>I have a problem with a purchase.</h3><p>Write to us with your order number. Refunds are handled by Google Play and the App Store.</p>"""),
    ("privacy", "tr"): ("Gizlilik Politikası", f"Son güncelleme: {UPDATED['tr']}", f"""
<p>Jellyland, Sefa Gök tarafından geliştirilen bir bulmaca oyunudur. Bu sayfa oyunun hangi bilgileri neden kullandığını anlatır.</p>
<h2>Telefonunda kalanlar</h2><p>Bölümlerin, yıldızların, canların, jokerlerin ve ayarların telefonunda saklanır. Oynamak için hesap açman gerekmez.</p>
<h2>Google veya Apple ile oturum açarsan</h2><p>Bu isteğe bağlıdır ve tek amacı ilerlemeni saklamaktır. Oturum açtığında:</p>
<ul><li>Google ile girersen hesabının e-posta adresi, adı ve profil fotoğrafı bağlantısı Google Firebase hesap sisteminde tutulur.</li><li>Apple ile girersen Apple'ın verdiği hesap numarası ve Apple paylaşırsa e-posta adresin (ya da Apple'ın gizli e-posta adresi) aynı sistemde tutulur. Adını istemeyiz.</li><li>Bitirdiğin bölümler, yıldızların ve açılan son bölüm Google Firebase veritabanında (Avrupa) saklanır.</li></ul>
<p>Bu bilgileri reklam için kullanmayız ve satmayız.</p>
<h2>Reklamlar</h2><p>Oyundaki reklamları Google AdMob gösterir. AdMob; reklam kimliği, IP adresi, yaklaşık konum, cihaz bilgileri ve reklamlarla etkileşim gibi verileri reklam göstermek, ölçmek ve kötüye kullanımı önlemek için işleyebilir. Yasaların gerektirdiği ülkelerde reklamlardan önce iznin sorulur; kararını oyunda <b>Ayarlar › Reklam izni</b> ile değiştirebilirsin. iPhone'da ayrıca Apple'ın izin penceresi bir kez açılır; izin vermezsen oyun aynı çalışır, reklam kimliğin kullanılmaz ve reklamlar sana daha az uyarlanır. Bu kararı iPhone Ayarları'nda Gizlilik ve Güvenlik › Takip bölümünden değiştirebilirsin. Ayrıntılar: <a href="{GOOGLE}">Google, iş ortaklarının sitelerindeki ve uygulamalarındaki bilgileri nasıl kullanır</a>. Reklam kimliğini telefonunun ayarlarından sıfırlayabilir veya silebilirsin.</p>
<h2>Satın alımlar</h2><p>Ödemeleri Google Play veya App Store alır. Kart bilgilerini görmeyiz. Oyun yalnızca hangi ürünün satın alındığını ve sipariş numarasını öğrenir, bunları telefonunda saklar.</p>
<h2>Hesabını ve verilerini silme</h2><p>Oyunda <b>Ayarlar › Hesabı sil</b> adımını izle ya da <a href="/tr/hesap-silme">hesap silme sayfasına</a> bak.</p>
<h2>Çocuklar</h2><p>Oyun 13 yaşından küçük çocuklara yönelik değildir ve onlardan bilerek kişisel bilgi toplamayız.</p>
<h2>Bu web sitesi</h2><p>Bu site çerez kullanmaz ve ziyaretçileri izleyen bir araç içermez. Siteyi Google Firebase Hosting sunar; güvenlik için IP adreslerini kısa süre kaydedebilir.</p>
<h2>Değişiklikler ve iletişim</h2><p>Bu metin değişirse güncel hâli bu sayfada yayınlanır. Soruların için: {mail()}</p>"""),
    ("privacy", "en"): ("Privacy Policy", f"Last updated: {UPDATED['en']}", f"""
<p>Jellyland is a puzzle game developed by Sefa Gök. This page explains what information the game uses and why.</p>
<h2>What stays on your phone</h2><p>Your levels, stars, lives, jokers and settings are stored on your phone. You do not need an account to play.</p>
<h2>If you sign in with Google or Apple</h2><p>This is optional and its only purpose is to keep your progress. When you sign in:</p>
<ul><li>With Google, the email address, name and profile photo link of your account are kept in the Google Firebase account system.</li><li>With Apple, the account number Apple gives us and, if Apple shares it, your email address (or Apple's private relay address) are kept in the same system. We do not ask for your name.</li><li>The levels you finished, your stars and the last level you opened are stored in a Google Firebase database (Europe).</li></ul>
<p>We do not use this information for ads and we do not sell it.</p>
<h2>Ads</h2><p>Ads in the game are shown by Google AdMob. AdMob may process data such as the advertising ID, IP address, approximate location, device information and interactions with ads in order to show and measure ads and to prevent abuse. Where the law requires it, you are asked for consent before ads are shown; you can change your answer in the game under <b>Settings › Ad consent</b>. On iPhone, Apple's permission window also opens once; if you say no, the game plays the same, your advertising ID is not used and ads are less tailored to you. You can change this in iPhone Settings under Privacy & Security › Tracking. Details: <a href="{GOOGLE}">How Google uses information from sites or apps that use its services</a>. You can reset or delete the advertising ID in your phone's settings.</p>
<h2>Purchases</h2><p>Payments are handled by Google Play or the App Store. We never see your card details. The game only learns which product was bought and its order number, and keeps them on your phone.</p>
<h2>Deleting your account and data</h2><p>In the game, open <b>Settings › Delete account</b>, or see the <a href="/delete-account">account deletion page</a>.</p>
<h2>Children</h2><p>The game is not directed at children under 13 and we do not knowingly collect personal information from them.</p>
<h2>This website</h2><p>This site uses no cookies and no visitor tracking. It is served by Google Firebase Hosting, which may keep IP addresses for a short time for security.</p>
<h2>Changes and contact</h2><p>If this policy changes, the current version is published on this page. Questions: {mail()}</p>"""),
    ("delete", "tr"): ("Hesap silme", "Hesabını ve buluttaki ilerlemeni istediğin zaman silebilirsin.", f"""
<h2>Oyunun içinden</h2><ol><li>Jellyland'i aç ve <b>Ayarlar</b>'a gir.</li><li><b>Hesabı sil</b>'e dokun ve onayla.</li></ol><p>Hesabın ve buluttaki ilerlemen hemen silinir.</p>
<h2>Oyuna giremiyorsan</h2><p>Bağlı olan e-posta adresinden {mail(subject="Jellyland%20hesap%20silme")} adresine yaz. İsteğin en geç 30 gün içinde yerine getirilir.</p>
<h2>Neler silinir?</h2><ul><li>Google veya Apple hesabından gelen bilgiler (e-posta adresi ve varsa ad ile profil fotoğrafı bağlantısı)</li><li>Bulutta saklanan bölümlerin ve yıldızların</li></ul>
<p>Telefonundaki kayıtlar oyunu kaldırınca silinir. Satın alma kayıtlarını Google Play ve App Store kendi kurallarına göre tutar.</p>"""),
    ("delete", "en"): ("Delete account", "You can delete your account and cloud progress whenever you like.", f"""
<h2>In the game</h2><ol><li>Open Jellyland and go to <b>Settings</b>.</li><li>Tap <b>Delete account</b> and confirm.</li></ol><p>Your account and your progress in the cloud are deleted right away.</p>
<h2>If you cannot open the game</h2><p>Write to {mail(subject="Jellyland%20account%20deletion")} from the linked email address. Your request is completed within 30 days.</p>
<h2>What is deleted?</h2><ul><li>The details from your Google or Apple account (email address and, if present, name and profile photo link)</li><li>Your levels and stars stored in the cloud</li></ul>
<p>Data on your phone is removed when you uninstall the game. Google Play and the App Store keep purchase records under their own rules.</p>"""),
    ("terms", "tr"): ("Kullanım Koşulları", f"Son güncelleme: {UPDATED['tr']}", f"""
<p>Jellyland'i indirerek veya oynayarak bu koşulları kabul edersin. Oyunun geliştiricisi Sefa Gök'tür.</p>
<h2>Oyunu kullanma</h2><p>Oyunu kişisel eğlencen için, ücretsiz oynayabilirsin. Oyunu kopyalayamaz, satamaz, değiştirip dağıtamaz ya da hile araçlarıyla kullanamazsın.</p>
<h2>Yaş</h2><p>Oyun 13 yaş ve üzeri içindir. Ülkende reşit sayılmıyorsan satın alımlar için ebeveyninin izni gerekir.</p>
<h2>Satın alımlar</h2><p>Joker paketleri ve reklam kaldırma isteğe bağlıdır. Ödemeleri Google Play veya App Store alır, iadelerde onların kuralları ve yasal hakların geçerlidir. Jokerler oyun içindir, paraya çevrilemez ve başka hesaba aktarılamaz. Reklam kaldırma, banner ve tam ekran reklamları kaldırır; ödül için izlemeyi senin seçtiğin reklamlar kalır.</p>
<h2>İlerlemen</h2><p>Hesabını bağlamazsan ilerlemen yalnızca telefonunda durur ve oyunu kaldırınca kaybolabilir.</p>
<h2>Haklar</h2><p>Jellyland adı, çizimleri, bölümleri ve kodu Sefa Gök'e aittir. Müzik ve yazı tipleri kendi lisanslarıyla kullanılır.</p>
<h2>Değişiklikler ve sorumluluk</h2><p>Oyunu geliştirebilir, bir özelliğini değiştirebilir veya kaldırabiliriz. Oyunu hatasız ve kesintisiz tutmaya çalışırız ama bunu garanti edemeyiz. Yasaların sana tanıdığı tüketici hakları saklıdır.</p>
<h2>İletişim</h2><p>Soruların için: {mail()}</p>"""),
    ("terms", "en"): ("Terms of Use", f"Last updated: {UPDATED['en']}", f"""
<p>By downloading or playing Jellyland you accept these terms. The game is developed by Sefa Gök.</p>
<h2>Using the game</h2><p>You may play the game for free, for your own enjoyment. You may not copy it, sell it, distribute changed versions of it or use it with cheating tools.</p>
<h2>Age</h2><p>The game is for ages 13 and up. If you are not an adult in your country, you need a parent's permission for purchases.</p>
<h2>Purchases</h2><p>Joker packs and ad removal are optional. Payments are handled by Google Play or the App Store, and their rules and your legal rights apply to refunds. Jokers are for use in the game, cannot be exchanged for money and cannot be moved to another account. Ad removal takes away banner and full-screen ads; the ads you choose to watch for a reward remain.</p>
<h2>Your progress</h2><p>If you do not link an account, your progress stays only on your phone and may be lost when you uninstall the game.</p>
<h2>Rights</h2><p>The Jellyland name, artwork, levels and code belong to Sefa Gök. Music and fonts are used under their own licenses.</p>
<h2>Changes and liability</h2><p>We may improve the game and change or remove features. We try to keep it free of errors and interruptions but cannot guarantee it. Your consumer rights under the law are not affected.</p>
<h2>Contact</h2><p>Questions: {mail()}</p>"""),
}

def write(path, text):
    f = PUB / ("tr/index.html" if path == "/tr" else "index.html" if path == "/" else path.lstrip("/") + ".html")
    f.parent.mkdir(parents=True, exist_ok=True); f.write_text(text, encoding="utf-8", newline="\n")

for lang in ("tr", "en"):
    write(url("home", lang), home(lang))
    for page in ("support", "privacy", "terms", "delete"): write(url(page, lang), doc(page, lang, *DOCS[page, lang]))
t = T["en"]
write("/404", shell("home", "en", "Page not found | Jellyland", t["nf_p"], f'<div class="nf">{img("jelly-1.webp", "", 320, 320, False)}<h1>{t["nf_h"]}</h1><p>{t["nf_p"]}</p><p lang="tr">{T["tr"]["nf_p"]}</p><a class="btn" href="/">{t["nf_b"]}</a></div>', index=False))
(PUB / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8", newline="\n")
(PUB / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{a}</loc></url>\n" for p in PAGES.values() for a in p) + "</urlset>\n", encoding="utf-8", newline="\n")
(PUB / "site.webmanifest").write_text(json.dumps({"name": "Jellyland", "short_name": "Jellyland", "icons": [{"src": f"/img/icon-{s}.png", "sizes": f"{s}x{s}", "type": "image/png"} for s in (192, 512)], "theme_color": "#FFD3E2", "background_color": "#FFF7EE", "display": "browser"}, indent=1), encoding="utf-8", newline="\n")
print("ok")
