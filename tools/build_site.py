"""Writes the MCVC Games studio site: the home, Arcanomaly and About pages in English (/) and Turkish (/tr/).

The look is layout S2 in the Signal palette, approved by the owner on 8 Dec 2026 (review site studio-site-r2 and -r3);
the styles are in assets/studio.css. The policy pages (arcanomaly/privacy.html, terms.html) are not touched.

    python tools/build_site.py            the pages as they go live
    python tools/build_site.py --assets   also re-makes fonts, pictures and icons from their sources on the studio PC
    python tools/build_site.py --review   adds frames (class "slot") where pictures are still being drawn, for the
                                          owner's review only; never commit or push a --review build
"""
import os, sys, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://mcvcgames.com'

# ---------------------------------------------------------------- texts
EN, TR = 'en', 'tr'
T = {
    'nav': [('games', '/#games', 'Games', 'Oyunlar'), ('apps', '/#apps', 'Apps', 'Uygulamalar'),
            ('about', '/about/', 'About', 'Hakkımızda'), ('news', '/#news', 'News', 'Haberler'),
            ('contact', '/about/#contact', 'Contact', 'İletişim')],
    'menu': ('Menu', 'Menü'),
    'line': ('Small studio. Big fights. Worlds of our own.', 'Küçük stüdyo. Büyük savaşlar. Kendi dünyalarımız.'),
    'promo': ('An independent studio in Türkiye making action games for phones, with worlds and characters of our own.',
              'Türkiye\'de telefonlar için aksiyon oyunları yapan bağımsız bir stüdyo; dünyaları ve karakterleri kendimize ait.'),
    'first': ('Our first game, Arcanomaly, is in closed test on Google Play.', 'İlk oyunumuz Arcanomaly, Google Play\'de kapalı testte.'),
    'see': ('Our games', 'Oyunlarımız'),
    'aboutBtn': ('About the studio', 'Stüdyo hakkında'),
    'games': ('Our games', 'Oyunlarımız'),
    'apps': ('Apps and tools', 'Uygulamalar ve araçlar'),
    'news': ('Latest news', 'Son haberler'),
    'mascot': ('Kaharamamm in gaming gear', 'Kaharamamm, oyuncu ekipmanıyla'),
    'mascotAlt': ('Kaharamamm, the MCVC Games mascot, at his desk with a controller',
                  'Kaharamamm, MCVC Games\'in maskotu, masasında elinde oyun kumandasıyla'),
    'mascotSub': ('no swords, guns or goggles; drawn next', 'kılıç, silah ve gözlük yok; sıradaki çizim'),
    'photo': ('Your photo', 'Fotoğrafın'),
    'photoSub': ('send it when it suits you', 'uygun olduğunda gönder'),
    'studio': ('Studio', 'Stüdyo'),
    'title_home': ('MCVC Games · Action games for phones', 'MCVC Games · Telefonlar için aksiyon oyunları'),
}
ARC = {
    'hook': ('A kingdom died in a single night. Five years later, its dead got back up.',
             'Bir krallık tek bir gecede öldü. Beş yıl sonra ölüleri ayağa kalktı.'),
    'short': ('Survive the horde, bend time, and hunt the one who killed your kingdom.',
              'Sürüye dayan, zamanı bük, krallığını yok edenin peşine düş.'),
    'status': ('Closed test', 'Kapalı test'), 'genre': ('Action roguelite', 'Aksiyon roguelite'), 'free': ('Free', 'Ücretsiz'),
    'steer': ('You steer. He fights. The horde never stops coming.', 'Sen yönlendirirsin. O savaşır. Sürü hiç durmaz.'),
    'road': ('What waits on the road', 'Yolda seni neler bekliyor'),
    'feats': [('25 bosses across five lands, each guarding the end of its chapter.', 'Beş diyarda 25 boss, her biri kendi bölümünün sonunu bekliyor.'),
              ('Runs of ten to fifteen minutes. The next one always feels closer.', '10-15 dakikalık turlar. Bir sonraki hep biraz daha yakın gelir.'),
              ('The Endless Tower: 100 floors in one climb, your health carried from fight to fight.', 'Endless Tower: tek tırmanışta 100 kat, canın bir dövüşten ötekine taşınır.'),
              ('Plays offline. No account. Ads only when you want the reward.', 'Çevrimdışı oynanır. Hesap yok. Reklam yalnızca ödülü istediğinde.')],
    'join': ('Join the closed test', 'Kapalı teste katıl'),
    'joinIntro': ('Arcanomaly is in closed test on Google Play, for Android phones. Joining takes two minutes:',
                  'Arcanomaly, Android telefonlar için Google Play\'de kapalı testte. Katılmak iki dakika sürüyor:'),
    'steps': [('Join the testers\' group with the Google account on your Android phone: {g}', 'Android telefonundaki Google hesabıyla test grubuna katıl: {g}'),
              ('Join the test: {t}', 'Teste katıl: {t}'),
              ('Install Arcanomaly from Google Play (the link on that page). If it doesn\'t show yet, try again in an hour.',
               'Arcanomaly\'yi Google Play\'den yükle (o sayfadaki bağlantı). Hemen görünmezse bir saat sonra tekrar dene.'),
              ('Stay in the test for 14 days and keep the game installed. Post bugs and ideas in the group.',
               '14 gün testte kal ve oyunu silme. Hataları ve fikirlerini gruba yaz.')],
    'joinNote': ('Purchases in the test are real and charged, so you never need to buy anything to help.',
                 'Testteki satın almalar gerçek ve ücretli; yardım etmek için hiçbir şey satın alman gerekmiyor.'),
    'shots': ('Screenshots', 'Ekran görüntüleri'),
    'privacy': ('Privacy policy', 'Gizlilik politikası'), 'terms': ('Terms of service', 'Hizmet şartları'),
    'legalNote': ('', ' (İngilizce)'),
}
GROUP = 'https://groups.google.com/g/arcanomaly-testers'
TEST = 'https://play.google.com/apps/testing/com.mcvcgames.arcanomaly'
# True once Arcanomaly's real key art (wide enough for a full-width banner) replaces the stand-in crop
KEYART_FULL = True
# The eight store screenshots (owner's round-6 pick, 12 Dec 2026), one set per language: assets/store/screenshots/<lang>/
SHOTS = [('01-ambrose', 'Ambrose, the first boss', 'İlk boss Ambrose'), ('02-horde', 'Cutting through the horde', 'Sürüyü yararak'),
         ('03-cards', 'A new combo every run', 'Her turda yeni bir kombo'), ('04-ultimate', 'The ultimate', 'Ulti'),
         ('05-king-veleda', 'King Arsames and Veleda', 'Kral Arsames ve Veleda'), ('06-road', 'The Road, the world map', 'Yol, dünya haritası'),
         ('07-tower', 'The Tower', 'Kule'), ('08-skill-tree', 'The skill tree', 'Yetenek ağacı')]
APPS = [
    {'name': 'StreamCamels', 'icon': 'streamcamels',
     'd': ('An app for Kick streamers, with CamelBot: an AI chat bot that talks, moderates and runs your stream.',
           'Kick yayıncıları için bir uygulama; içinde CamelBot var: konuşan, moderasyon yapan ve yayınını yöneten bir yapay zekâ sohbet botu.')},
    {'name': 'Lore-Forge', 'icon': 'loreforge',
     'd': ('Write your game worlds. Catch the contradictions. A free, offline desktop app for the worlds, lore and stories of your games.',
           'Oyun dünyalarını yaz, çelişkileri yakala. Oyunlarının dünyası, lore\'u ve hikâyeleri için ücretsiz, çevrimdışı bir masaüstü uygulaması.')},
    {'name': 'SpectraStage', 'mono': 'SS',
     'd': ('Run, automate and watch interactive livestream experiences across streaming platforms, from one local app.',
           'Etkileşimli yayın deneyimlerini birden çok platformda tek bir yerel uygulamadan çalıştır, otomatikleştir ve izle.')},
    {'name': 'Conclavier', 'icon': 'conclavier',
     'd': ('A local-first desktop AI workspace: projects, conversations, files and AI connections in one place.',
           'Yerel öncelikli bir masaüstü yapay zekâ çalışma alanı: projeler, sohbetler, dosyalar ve yapay zekâ bağlantıları tek yerde.')},
]
NEWS = [('2026-12-08', '8 Dec 2026', '8 Ara 2026', 'Arcanomaly\'s closed test is live on Google Play', 'Arcanomaly\'nin kapalı testi Google Play\'de başladı', 'Arcanomaly'),
        ('2026-12-08', '8 Dec 2026', '8 Ara 2026', 'Our new home: mcvcgames.com', 'Yeni adresimiz: mcvcgames.com', ('Studio', 'Stüdyo')),
        ('2026-12-07', '7 Dec 2026', '7 Ara 2026', 'Online leaderboards and Tower seasons come to Arcanomaly', 'Arcanomaly\'ye çevrimiçi sıralamalar ve Kule sezonları geliyor', 'Arcanomaly')]
F = {'name': 'Ahmet Kadir Zengin', 'role': ('Founder', 'Kurucu'), 'more': ('More about me', 'Hakkımda daha fazlası'), 'url': 'https://ahmetkadirzengin.com',
     'p': ('I\'m a software engineer from Ankara. I started out building Android and Unity apps, and MCVC Games is where I make the games I want to play: hard-hitting action, with worlds and characters of our own. I also stream on Kick.',
           'Ankara\'dan bir yazılım mühendisiyim. Android ve Unity uygulamaları geliştirerek başladım; MCVC Games ise oynamak istediğim oyunları yaptığım yer: kendi dünyaları ve karakterleri olan, sert aksiyonlu oyunlar. Kick\'te yayın da yapıyorum.')}
ABOUT = {
    'title': ('The studio', 'Stüdyo'),
    'mascotRole': ('Our mascot', 'Maskotumuz'),
    'mascotP': ('The studio\'s mascot, and the hero of Arcanomaly.', 'Stüdyonun maskotu ve Arcanomaly\'nin kahramanı.'),
    'make': ('What we make', 'Ne yapıyoruz'),
    'makeGames': ('Action games for phones. The first, Arcanomaly, is in closed test on Google Play.',
                  'Telefonlar için aksiyon oyunları. İlki Arcanomaly, Google Play\'de kapalı testte.'),
    'makeApps': ('Apps for streamers and game writers: StreamCamels, Lore-Forge and more on the way.',
                 'Yayıncılar ve oyun yazarları için uygulamalar: StreamCamels, Lore-Forge ve yoldakiler.'),
    'contact': ('Contact', 'İletişim'),
    'contactP': ('Players, press and partners: write to us.', 'Oyuncular, basın ve iş ortakları: bize yazın.'),
}
EMAIL = 'mcvcgamesdev@gmail.com'
# the studio's channels (owner, 13 Dec 2026); Kick and Twitch are Kaharamamm's streams
SOCIAL = [('YouTube', 'https://www.youtube.com/@MCVCGames'), ('X', 'https://x.com/MCVCGames'),
          ('Instagram', 'https://www.instagram.com/mcvcgames/'), ('Discord', 'https://discord.gg/7mhvsmBcZa'), ('Kick', 'https://kick.com/mcvckaharamamm'),
          ('Twitch', 'https://www.twitch.tv/mcvckaharamamm')]
FOLLOW = ('Follow us', 'Bizi takip edin')


def social_links():
    return ''.join('<a href="%s" rel="me noopener" target="_blank">%s</a>' % (url, name) for name, url in SOCIAL)


def t(pair, lang):
    return pair[0] if lang == EN else pair[1]


def u(lang, path):
    """A site path in this page's language."""
    return ('/tr' + path) if lang == TR else path


# ---------------------------------------------------------------- pieces
frames = []
REVIEW = '--review' in sys.argv


def slot(cls, a, b):
    # a picture still being drawn: a frame in review builds, nothing in the live build (the layout closes up)
    if not REVIEW:
        return ''
    frames.append(a)
    return '<div class="slot %s"><span>%s<small>%s</small></span></div>' % (cls, a, b)


def header(lang, page, on):
    other = TR if lang == EN else EN
    nav = ''.join('<a%s href="%s">%s</a>' % (' class="on" aria-current="page"' if k == on else '', u(lang, p), en if lang == EN else tr)
                  for k, p, en, tr in T['nav'])
    if lang == EN:
        sw = '<b>EN</b><span>/</span><a href="%s" hreflang="tr" lang="tr">TR</a>' % u(other, page)
    else:
        sw = '<a href="%s" hreflang="en" lang="en">EN</a><span>/</span><b>TR</b>' % u(other, page)
    return ('<header class="top"><div class="wrap"><a class="logo" href="%s"><img src="/assets/img/mcvc-games-logo.svg" alt="MCVC Games" width="120" height="46"></a>'
            '<nav aria-label="%s">%s</nav><div class="lang">%s</div>'
            '<details class="menu"><summary>%s</summary><div class="drop">%s<div class="lang">%s</div></div></details></div></header>'
            % (u(lang, '/'), t(('Main', 'Ana menü'), lang), nav, sw, t(T['menu'], lang), nav, sw))


def footer(lang):
    apps = ''.join('<span class="t">%s</span>' % a['name'] for a in APPS)
    studio = ''.join('<a href="%s">%s</a>' % (u(lang, p), en if lang == EN else tr) for k, p, en, tr in T['nav'] if k in ('about', 'news', 'contact'))
    return ('<footer><div class="wrap"><div class="cols">'
            '<div><div class="flogo"><img src="/assets/img/mcvc-games-logo.svg" alt="MCVC Games" width="156" height="60" loading="lazy"></div>'
            '<p class="mid" style="margin:16px 0 0;max-width:320px;font-size:15px">%s</p></div>'
            '<div><h4>%s</h4><a href="%s">Arcanomaly</a><h4 style="margin-top:22px">%s</h4>%s</div>'
            '<div><h4>%s</h4>%s</div><div><h4>%s</h4>%s</div></div>'
            '<div class="small">© 2026 MCVC Games · Ankara, Türkiye · <a href="mailto:%s">%s</a> · %s</div></div></footer>'
            % (t(T['promo'], lang), t(('Games', 'Oyunlar'), lang), u(lang, '/arcanomaly/'), t(('Apps', 'Uygulamalar'), lang), apps,
               t(T['studio'], lang), studio, t(FOLLOW, lang), social_links(), EMAIL, EMAIL, t(('This site sets no cookies.', 'Bu site çerez kullanmaz.'), lang)))


def org_ld():
    import json
    d = {'@context': 'https://schema.org', '@type': 'Organization', 'name': 'MCVC Games', 'url': SITE,
         'logo': SITE + '/assets/img/apple-touch-icon.png', 'email': EMAIL, 'sameAs': [url for _, url in SOCIAL]}
    return '<script type="application/ld+json">%s</script>\n' % json.dumps(d, ensure_ascii=False)


def page(lang, path, title, desc, body, on=''):
    alt = lambda lg: SITE + u(lg, path)
    return ('<!doctype html>\n<html lang="%s">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="%s">\n'
            '<link rel="alternate" hreflang="en" href="%s">\n<link rel="alternate" hreflang="tr" href="%s">\n<link rel="alternate" hreflang="x-default" href="%s">\n'
            '<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">\n<link rel="icon" href="/assets/img/favicon-32.png" sizes="32x32" type="image/png">\n'
            '<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">\n<meta name="theme-color" content="#0F0F0F">\n'
            '<meta property="og:type" content="website">\n<meta property="og:site_name" content="MCVC Games">\n<meta property="og:title" content="%s">\n'
            '<meta property="og:description" content="%s">\n<meta property="og:url" content="%s">\n<meta property="og:image" content="%s/assets/img/og-card.png">\n'
            '<meta property="og:locale" content="%s">\n<meta name="twitter:card" content="summary_large_image">\n'
            '<link rel="preload" href="/assets/fonts/BarlowSemiCondensed-700.woff2" as="font" type="font/woff2" crossorigin>\n'
            '<link rel="stylesheet" href="/assets/studio.css">\n%s</head>\n<body>\n%s\n<main>\n%s\n</main>\n%s\n</body>\n</html>\n'
            % (lang, title, desc, alt(lang), alt(EN), alt(TR), alt(EN), title, desc, alt(lang), SITE, 'en_US' if lang == EN else 'tr_TR',
               org_ld() if path == '/' else '', header(lang, path, on), body, footer(lang)))


def app_icon(a):
    if 'icon' in a:
        return '<div class="ic"><img src="/assets/img/apps/%s.png" alt="" width="60" height="60" loading="lazy"></div>' % a['icon']
    return '<div class="ic mono" aria-hidden="true">%s</div>' % a['mono']


def news(lang):
    items = ''.join('<article class="item"><time class="date" datetime="%s">%s</time><h3>%s</h3><span class="chip">%s</span></article>'
                    % (d, en if lang == EN else tr, he if lang == EN else ht, tag if isinstance(tag, str) else t(tag, lang))
                    for d, en, tr, he, ht, tag in NEWS)
    return '<section class="sec alt" id="news"><div class="wrap"><div class="sec-h"><h2>%s</h2></div><div class="news">%s</div></div></section>' % (t(T['news'], lang), items)


# ---------------------------------------------------------------- pages
def mascot_img(lang, cls):
    # the owner's pick D on the review site's studio-mascot page (8 Dec 2026)
    return ('<div class="%s pic"><img src="/assets/img/kaharamamm-desk.jpg" alt="%s" width="960" height="720"></div>'
            % (cls, t(T['mascotAlt'], lang)))


def home(lang):
    art = mascot_img(lang, 'art')
    b = ('<section class="lead"><div class="wrap%s"><div class="txt"><h1>%s</h1><p>%s</p><div class="btns"><a class="btn" href="#games">%s</a>'
         '<a class="tlink" href="%s">%s</a></div></div>%s</div></section>'
         % ('' if art else ' solo', t(T['line'], lang), t(T['first'], lang), t(T['see'], lang), u(lang, '/about/'), t(T['aboutBtn'], lang),
            art))
    b += ('<section id="games"><div class="wrap"><h2 class="vh">%s</h2><div class="wall games"><a class="tile game" href="%s">'
          '<img src="/assets/img/arcanomaly/keyart.jpg" alt="" width="1774" height="887">'
          '<div class="cap"><div class="chips"><span class="chip on">%s</span><span class="chip" lang="en">Android</span></div><h3>Arcanomaly</h3><span class="mid">%s</span></div></a></div></div></section>'
          % (t(T['games'], lang), u(lang, '/arcanomaly/'), t(ARC['status'], lang), t(ARC['short'], lang)))
    b += ('<section id="apps"><div class="wrap"><h2 class="wall-h">%s</h2><div class="wall">%s'
          '<a class="tile app wide" href="%s"><div class="role">%s</div><div><h3>%s</h3><p>%s</p></div></a></div></div></section>'
          % (t(T['apps'], lang), ''.join('<div class="tile app">%s<div><h3>%s</h3><p>%s</p></div></div>' % (app_icon(a), a['name'], t(a['d'], lang)) for a in APPS),
             u(lang, '/about/'), t(F['role'], lang), F['name'], t(F['p'], lang)))
    b += news(lang)
    return page(lang, '/', t(T['title_home'], lang), t(T['promo'], lang), b)


def show_url(url):
    # the address as link text, allowed to wrap after each slash on phones (never mid-word)
    return url.replace('https://', '').replace('/', '/<wbr>')


def arcanomaly(lang):
    steps = ''.join('<li><span>%s</span></li>' % t(s, lang).format(g='<a href="%s">%s</a>' % (GROUP, show_url(GROUP)),
                                                                      t='<a href="%s">%s</a>' % (TEST, show_url(TEST)))
                    for s in ARC['steps'])
    sl = 'en' if lang == EN else 'tr'
    shots = ''.join('<a href="/assets/img/arcanomaly/%s/%s-1920.jpg"><img src="/assets/img/arcanomaly/%s/%s-1280.jpg" alt="%s" width="1280" height="720" loading="lazy"></a>'
                    % (sl, n, sl, n, en if lang == EN else tr) for n, en, tr in SHOTS)
    art = '<img class="keyart%s" src="/assets/img/arcanomaly/keyart.jpg" alt="Arcanomaly" width="1774" height="887">' % (' full' if KEYART_FULL else '')
    if not KEYART_FULL:  # the stand-in crop is 1070 px wide: keep it at the content width so it is never blown up
        art = '<div class="wrap kwrap">%s</div>' % art
    b = ('<section>' + art +
         '<div class="gbar"><div class="wrap"><div class="chips"><span class="chip on">%s</span><span class="chip" lang="en">Android</span><span class="chip">%s</span><span class="chip">%s</span></div>'
         '<h1>%s</h1><div class="btns"><a class="btn" href="#join">%s</a><a class="tlink" href="#shots">%s</a></div></div></div></section>'
         % (t(ARC['status'], lang), t(ARC['genre'], lang), t(ARC['free'], lang), t(ARC['short'], lang), t(ARC['join'], lang), t(ARC['shots'], lang)))
    b += ('<section class="sec alt"><div class="wrap twocol"><div><h2>%s</h2><p class="mid">%s</p></div><div><h3>%s</h3><ul class="feats">%s</ul></div></div></section>'
          % (t(ARC['hook'], lang), t(ARC['steer'], lang), t(ARC['road'], lang), ''.join('<li>%s</li>' % t(f, lang) for f in ARC['feats'])))
    b += ('<section class="sec" id="join"><div class="wrap"><div class="sec-h"><h2>%s</h2></div><p class="mid" style="margin:0 0 22px;max-width:820px">%s</p>'
          '<ol class="steps">%s</ol><p class="note">%s</p></div></section>'
          % (t(ARC['join'], lang), t(ARC['joinIntro'], lang), steps, t(ARC['joinNote'], lang)))
    b += ('<section class="sec alt" id="shots"><div class="wrap"><div class="sec-h"><h2>%s</h2></div><div class="gallery">%s</div>'
          '<div class="legal" style="margin-top:36px"><a href="/arcanomaly/privacy.html">%s</a><a href="/arcanomaly/terms.html">%s</a><span>%s</span></div></div></section>'
          % (t(ARC['shots'], lang), shots, t(ARC['privacy'], lang), t(ARC['terms'], lang), t(ARC['legalNote'], lang).strip()))
    return page(lang, '/arcanomaly/', 'Arcanomaly · MCVC Games', t(ARC['short'], lang), b, 'games')


def about(lang):
    b = '<section class="pagehead"><div class="wrap"><h1>%s</h1><p>%s</p></div></section>' % (t(ABOUT['title'], lang), t(T['promo'], lang))
    photo = slot('photo', t(T['photo'], lang), t(T['photoSub'], lang))
    mascot = mascot_img(lang, 'shot')
    b += ('<section class="sec"><div class="wrap founder%s">%s<div><div class="role">%s</div><h2 style="font-size:34px">%s</h2><p>%s</p>'
          '<div class="btns" style="margin-top:20px"><a class="btn ghost" href="%s">%s →</a></div></div></div></section>'
          % ('' if photo else ' solo', photo, t(F['role'], lang), F['name'], t(F['p'], lang), F['url'], t(F['more'], lang)))
    b += ('<section class="sec alt"><div class="wrap founder wide%s">%s<div><div class="role">%s</div><h2 style="font-size:34px">Kaharamamm</h2><p>%s</p></div></div></section>'
          % ('' if mascot else ' solo', mascot, t(ABOUT['mascotRole'], lang), t(ABOUT['mascotP'], lang)))
    b += ('<section class="sec"><div class="wrap"><div class="sec-h"><h2>%s</h2></div><div class="grid2">'
          '<a class="card" href="%s"><h3>%s</h3><p>%s</p></a><a class="card" href="%s"><h3>%s</h3><p>%s</p></a></div></div></section>'
          % (t(ABOUT['make'], lang), u(lang, '/arcanomaly/'), t(('Games', 'Oyunlar'), lang), t(ABOUT['makeGames'], lang),
             u(lang, '/#apps'), t(('Apps', 'Uygulamalar'), lang), t(ABOUT['makeApps'], lang)))
    b += ('<section class="sec alt" id="contact"><div class="wrap"><div class="sec-h"><h2>%s</h2></div><p class="mid" style="margin:0 0 12px">%s</p>'
          '<p class="contact" style="margin:0"><a href="mailto:%s">%s</a></p>'
          '<h3 class="follow-h">%s</h3><div class="social">%s</div></div></section>'
          % (t(ABOUT['contact'], lang), t(ABOUT['contactP'], lang), EMAIL, EMAIL, t(FOLLOW, lang), social_links()))
    return page(lang, '/about/', '%s · MCVC Games' % t(ABOUT['title'], lang), t(T['promo'], lang), b, 'about')


# ---------------------------------------------------------------- assets (studio PC only)
SRC = {
    # Arcanomaly's key art, night, approved 8 Dec 2026 (round-2 'yes' after the runner fix, round 3; Lore session)
    'keyart': 'D:/Claude-Assets/09-Generated/Arcanomaly/store/banner/banner-master-1774-no-name.png',
    # Kaharamamm at his desk: the owner's pick D (studio-mascot page, 8 Dec 2026), with a bare left wrist since 13 Dec 2026
    # (owner: the mascot wears no watch or strap any more; only the wrist was edited, the rest is the approved picture)
    'mascot': 'D:/MCVC-Games-Materials/Branding/Mascot/Kaharamamm-Studio-Desk/kaharamamm-studio-desk-v2-shorter-neck.png',
    'logo': 'D:/MCVC-Games-Materials/Branding/Logos/MCVC-Games-Logo/mcvc-games-logo.svg',
    'logo_big': 'D:/MCVC-Games-Materials/Branding/Logos/MCVC-Games-Logo/mcvc-games-logo-on-black-2456.png',
    'icon_m': 'D:/MCVC-Games-Materials/Branding/Logos/MCVC-Games-Logo/mcvc-games-mark-512.png',
    'mark': 'D:/MCVC-Games-Materials/Branding/Logos/MCVC-Games-Logo/mcvc-games-mark-512.svg',
    'intro_trace': 'D:/Claude-Assets/_review/arcanomaly/pending/studio-site-r2/intro_trace.js',
    'shots': 'D:/Unity Projects/Arcanomaly/assets/store/screenshots/',
    'apps': 'D:/Claude-Assets/_review/arcanomaly/pending/studio-site-r2/art/',
    # an app's own icon where its repository makes one: StreamCamels' icon "B" (owner, 13 Dec 2026; scripts/make-icons.py there)
    'app_icon': {'streamcamels': 'C:/Users/shado/Desktop/Projects/CamelBot-v2/build/icon-master.png',
                 # Conclavier's icon A1 (owner, 21 Dec 2026; its D342), the app was called Hermesona before
                 'conclavier': 'C:/Users/shado/Desktop/Projects/Conclavier/workspace/renderer/conclavier.ico'},
    'fonts': 'D:/Claude-Assets/_review/arcanomaly/pending/studio-site-r2/fonts/',
    'ofl': 'D:/Unity Projects/Arcanomaly/game/Assets/Arcanomaly/Resources/UI/Fonts/',
}


def assets():
    import json
    from PIL import Image
    from fontTools.ttLib import TTFont
    img = os.path.join(ROOT, 'assets', 'img')
    for d in (img, os.path.join(img, 'arcanomaly'), os.path.join(img, 'apps'), os.path.join(ROOT, 'assets', 'fonts')):
        os.makedirs(d, exist_ok=True)
    shutil.copy(SRC['logo'], os.path.join(img, 'mcvc-games-logo.svg'))
    # favicon: the logo's M with its red shadow over a white line (the final logo, style 2b, 12 Dec 2026)
    shutil.copy(SRC['mark'], os.path.join(img, 'favicon.svg'))
    m = Image.open(SRC['icon_m']).convert('RGB')
    m.resize((32, 32), Image.LANCZOS).save(os.path.join(img, 'favicon-32.png'), optimize=True)
    m.resize((180, 180), Image.LANCZOS).save(os.path.join(img, 'apple-touch-icon.png'), optimize=True)
    big = Image.open(SRC['logo_big']).convert('RGB')
    w = 820
    card = Image.new('RGB', (1200, 630), (15, 15, 15))
    lg = big.resize((w, round(big.height * w / big.width)), Image.LANCZOS)
    card.paste(lg, ((1200 - w) // 2, (630 - lg.height) // 2))
    card.save(os.path.join(img, 'og-card.png'), optimize=True)
    for sl in ('en', 'tr'):
        os.makedirs(os.path.join(img, 'arcanomaly', sl), exist_ok=True)
        for n, _, _ in SHOTS:
            im = Image.open(SRC['shots'] + sl + '/' + n + '.jpg').convert('RGB')
            im.resize((1920, 1080), Image.LANCZOS).save(os.path.join(img, 'arcanomaly', sl, n + '-1920.jpg'), quality=80, optimize=True, progressive=True)
            im.resize((1280, 720), Image.LANCZOS).save(os.path.join(img, 'arcanomaly', sl, n + '-1280.jpg'), quality=80, optimize=True, progressive=True)
    # Arcanomaly's key art (home tile + game page banner): the approved night scene without the name
    Image.open(SRC['keyart']).convert('RGB').save(
        os.path.join(img, 'arcanomaly', 'keyart.jpg'), quality=85, optimize=True, progressive=True)
    Image.open(SRC['mascot']).convert('RGB').resize((960, 720), Image.LANCZOS).save(
        os.path.join(img, 'kaharamamm-desk.jpg'), quality=86, optimize=True, progressive=True)
    for a in APPS:
        if 'icon' in a:
            Image.open(SRC['app_icon'].get(a['icon'], SRC['apps'] + a['icon'] + '-icon.png')).convert('RGBA').resize((120, 120), Image.LANCZOS).save(os.path.join(img, 'apps', a['icon'] + '.png'), optimize=True)
    fonts = {'Barlow-500': 'Barlow-500.ttf', 'Barlow-600': 'Barlow-600.ttf', 'Barlow-700': 'Barlow-700.ttf',
             'BarlowSemiCondensed-700': 'BarlowSemiCondensed-Bold.ttf', 'BarlowSemiCondensed-800': 'BarlowSemiCondensed-ExtraBold.ttf'}
    for out, src in fonts.items():
        f = TTFont(SRC['fonts'] + src)
        f.flavor = 'woff2'
        f.save(os.path.join(ROOT, 'assets', 'fonts', out + '.woff2'))
    shutil.copy(SRC['ofl'] + 'Barlow-OFL.txt', os.path.join(ROOT, 'assets', 'fonts', 'Barlow-OFL.txt'))
    shutil.copy(SRC['ofl'] + 'BarlowSemiCondensed-OFL.txt', os.path.join(ROOT, 'assets', 'fonts', 'BarlowSemiCondensed-OFL.txt'))


def write(rel, html):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8', newline='\n').write(html)


if __name__ == '__main__':
    if '--assets' in sys.argv:
        assets()
    for lang in (EN, TR):
        base = '' if lang == EN else 'tr/'
        write(base + 'index.html', home(lang))
        write(base + 'arcanomaly/index.html', arcanomaly(lang))
        write(base + 'about/index.html', about(lang))
    if frames:
        print('REVIEW BUILD: %d frames for pictures still being drawn. Do not commit or push; run without --review first.' % len(frames))
    print('built' + (' (review)' if REVIEW else ' (live)'))
