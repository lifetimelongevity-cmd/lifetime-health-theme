#!/usr/bin/env python3
"""
Baut die statische Vorschau des Bundle-Baukastens (sections/lt-bundle-bau.liquid).

Aufruf aus lifetime-health-theme/:  python3 docs/bundle-seite/baue-vorschau.py [ab:prozent …] [--ziel datei.html]
  ohne Stufen: die Stufen aus templates/page.bundle.json; Beispiel: 2:10 3:20 4:25 --ziel vorschau-3-stufen.html
Ergebnis: docs/bundle-seite/vorschau.html, ansehen unter
          http://localhost:8789/bundle-seite/vorschau.html (Handy 375, Desktop 1280).

CSS und Skript kommen unverändert aus der Section, das Markup ist hier nachgebaut
(gleiche Klassen und data-Attribute). Produkte und Preise stehen in produkte.json
(Shopify-Stand 01.12.2026). Warenkorb und Kasse sind in der Vorschau stillgelegt.
"""
import html, json, pathlib, re, sys

ORDNER = pathlib.Path(__file__).resolve().parent
THEME = ORDNER.parent.parent
sec = (THEME / 'sections' / 'lt-bundle-bau.liquid').read_text(encoding='utf-8')
tpl = json.loads((THEME / 'templates' / 'page.bundle.json').read_text(encoding='utf-8'))['sections']['main']
produkte = json.loads((ORDNER / 'produkte.json').read_text(encoding='utf-8'))
css = re.search(r'<style>(.*?)</style>', sec, re.S).group(1)
js = re.search(r'<script>\n(.*?)</script>', sec, re.S).group(1)
theme_css = (THEME / 'assets' / 'theme.css').read_text(encoding='utf-8')
head_css = (THEME / 'assets' / 'crs-section-headings.css').read_text(encoding='utf-8')
icons = (THEME / 'snippets' / 'lt-bdl-icon.liquid').read_text(encoding='utf-8')

def icon(name):
    d = re.search(r"when '%s' -%%\}\s*(<path[^\n]*/>)" % name, icons).group(1)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="1em" height="1em" '
            'fill="currentColor" aria-hidden="true" focusable="false">' + d + '</svg>')

st = tpl['settings']
args = sys.argv[1:]
ziel = 'vorschau.html'
if '--ziel' in args:
    ziel = args[args.index('--ziel') + 1]
    args = args[:args.index('--ziel')]
stufen_roh = [tuple(int(y) for y in x.split(':')) for x in args] or [(st['menge_%d' % i], st['rabatt_%d' % i]) for i in (1, 2, 3)]
r = [(ab, pct) for ab, pct in stufen_roh if pct > 0]
e = html.escape
geld = lambda c: ('%d,%02d €' % (c // 100, c % 100))
nach_handle = {p['handle']: p for p in produkte}
pillen = ''.join('<li data-stufe="%d"><b>%d&nbsp;%%</b><span data-noch></span></li>' % (ab, pct) for ab, pct in r)
stapel = ''.join('<button type="button" class="lt-bdl__stapel-karte" data-stapel="%s" aria-pressed="false" hidden></button>' % e(tpl['blocks'][k]['settings']['items']) for k in tpl['block_order'])

karten = []
for n, h in enumerate([x.strip() for x in st['handles'].split(',')], 1):
    p = nach_handle.get(h)
    if not p:
        continue
    var = json.dumps([{'id': v['id'], 'titel': v['titel'], 'preis': v['preis'], 'grund': 0, 'bezug': ''} for v in p['varianten']], ensure_ascii=False)
    groessen = ''
    if len(p['varianten']) > 1:
        groessen = '<div class="lt-bdl__groessen" role="radiogroup" aria-label="Größe">' + ''.join(
            '<button type="button" role="radio" aria-checked="false" data-variante="%d">%s</button>' % (v['id'], e(v['titel'])) for v in p['varianten']) + '</div>'
    karten.append('''<li class="lt-bdl__karte" data-karte data-pid="%(id)d" data-handle="%(handle)s" data-titel="%(titel)s">
  <script type="application/json" data-varianten>%(var)s</script>
  <div class="lt-bdl__bildrahmen">
    <button type="button" class="lt-bdl__bild" data-waehlen aria-label="%(titel)s wählen"><img src="%(bild)s&width=480" width="480" height="480" alt="%(titel)s" loading="lazy" data-bild></button>
    <span class="lt-bdl__haken" aria-hidden="true">%(check)s</span>
    <a class="lt-bdl__info" href="#" aria-label="Details zu %(titel)s">%(info)s</a>
    <div class="lt-bdl__menge">
      <button type="button" class="lt-bdl__weniger" data-minus aria-label="Ein %(titel)s weniger">%(minus)s</button>
      <span class="lt-bdl__anzahl" data-anzahl aria-live="polite">0</span>
      <button type="button" class="lt-bdl__mehr" data-plus aria-label="Ein %(titel)s mehr">%(plus)s</button>
    </div>
  </div>
  <p class="lt-bdl__name">%(titel)s</p>
  %(groessen)s
  <p class="lt-bdl__preis"><b data-preis>%(preis)s</b> <s data-alt></s></p>
  <p class="lt-bdl__grund" data-grund></p>
  %(forschung)s
</li>''' % dict(id=p['id'], handle=e(p['handle']), titel=e(p['titel']), var=var, bild=e(p['bild']), check=icon('check'), info=icon('info'),
                minus=icon('minus'), plus=icon('plus'), groessen=groessen, preis=geld(p['varianten'][0]['preis']),
                forschung='<p class="lt-bdl__forschung">Nur zu Forschungs- und Analysezwecken</p>' if h == 'lifetime-nmn' else ''))

sub = st.get('subheading', '')
seite = '''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vorschau: Bundle-Baukasten (%(r)s)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700&display=swap" rel="stylesheet">
<style>%(theme_css)s</style>
<style>%(head_css)s</style>
<style>body { margin: 0; background: var(--color-paper); }</style>
</head>
<body>
<script>
  // Vorschau: Warenkorb leer, Kasse stillgelegt
  window.fetch = function (url) {
    return Promise.resolve({ ok: true, json: function () { return Promise.resolve(String(url).indexOf('cart.js') > -1 ? { items: [] } : {}); } });
  };
</script>
<lt-bundle-bau class="lt-bdl" data-symbol="€" data-versand-kosten="490" data-versand-frei="4900" data-vorauswahl="true" data-stufen="%(stufen_data)s">
  <div class="lt-bdl__wrap">
    <div class="lt-bdl__inhalt">
      <div class="lt-bdl__kopf">
        <div class="crs-heading-stack crs-heading-stack--align-left crs-heading-stack--headline-lg">
          <div class="crs-heading-stack__pair">
            <h1 class="crs-heading-stack__title">%(heading)s</h1>
            %(sub)s
          </div>
        </div>
      </div>
      <div class="lt-bdl__layout">
        <div class="lt-bdl__haupt">
          <div class="lt-bdl__stapel">%(stapel)s</div>
          <ul class="lt-bdl__grid">%(karten)s</ul>
        </div>
        <aside class="lt-bdl__kasse is-leer" data-kasse aria-label="Deine Auswahl">
          <ol class="lt-bdl__pillen" aria-label="Rabattstufen">%(pillen)s</ol>
          <ul class="lt-bdl__liste" data-liste></ul>
          <p class="lt-bdl__extra" data-extra hidden></p>
          <div class="lt-bdl__summe">
            <div class="lt-bdl__zahl" aria-live="polite">
              <p class="lt-bdl__gesamt"><b data-gesamt></b> <s data-gesamt-alt></s></p>
              <p class="lt-bdl__spar"><span data-spar></span><span class="lt-bdl__versand" data-versand></span></p>
              <p class="lt-bdl__leer">Tippe Produkte an</p>
            </div>
            <div class="lt-bdl__los">
              <button type="button" class="lt-bdl__knopf" data-kaufen disabled>Zur Kasse</button>
            </div>
          </div>
          <p class="lt-bdl__fehler" data-fehler role="alert" hidden></p>
        </aside>
      </div>
    </div>
  </div>
  <template data-icon-truck>%(truck)s</template>
  <script type="application/json" data-rabatt-ids>[%(ids)s, 0]</script>
</lt-bundle-bau>
<style>%(css)s</style>
<script>
%(js)s</script>
</body>
</html>
''' % dict(r=' / '.join('%d %% ab %d' % (pct, ab) for ab, pct in r), theme_css=theme_css, head_css=head_css, stufen_data=','.join('%d:%d' % x for x in r),
           heading=e(st.get('heading') or 'Stell dir dein Bundle zusammen'),
           sub=('<p class="crs-heading-stack__subtitle">%s</p>' % e(sub)) if sub else '', stapel=stapel,
           karten='\n'.join(karten), pillen=pillen, truck=icon('truck'), ids=', '.join(str(p['id']) for p in produkte), css=css, js=js)
(ORDNER / ziel).write_text(seite, encoding='utf-8')
print(ziel, 'geschrieben,', len(karten), 'Produkte, Stufen', r)
