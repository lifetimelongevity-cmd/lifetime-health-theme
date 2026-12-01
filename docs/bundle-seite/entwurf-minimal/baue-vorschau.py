#!/usr/bin/env python3
"""
Baut die statische Vorschau des ENTWURFS „Bundle-Seite minimal“
(docs/bundle-seite/entwurf-minimal/lt-bundle-bau.liquid, nicht produktiv).

Aufruf aus lifetime-health-theme/:  python3 docs/bundle-seite/entwurf-minimal/baue-vorschau.py
Ergebnis: docs/bundle-seite/vorschau-minimal.html, ansehen unter
          http://localhost:8789/bundle-seite/vorschau-minimal.html (Handy 375, Desktop 1280).
Zum Vergleich daneben: http://localhost:8789/bundle-seite/vorschau.html (Produktiv-Section).

CSS und Skript kommen unverändert aus der Entwurfs-Section, das Markup ist hier nachgebaut
(gleiche Klassen und data-Attribute). Produkte, Reihenfolge, Stufen und Überschrift kommen
aus templates/page.bundle.json, die Vorauswahl ist der erste Stapel von dort. Preise stehen
in ../produkte.json (Shopify-Stand 01.12.2026). Warenkorb und Kasse sind stillgelegt.
"""
import html, json, pathlib, re

ORDNER = pathlib.Path(__file__).resolve().parent
SEITE = ORDNER.parent
THEME = SEITE.parent.parent
sec = (ORDNER / 'lt-bundle-bau.liquid').read_text(encoding='utf-8')
tpl = json.loads((THEME / 'templates' / 'page.bundle.json').read_text(encoding='utf-8'))['sections']['main']
produkte = json.loads((SEITE / 'produkte.json').read_text(encoding='utf-8'))
css = re.search(r'<style>(.*?)</style>', sec, re.S).group(1)
js = re.search(r'<script>\n(.*?)</script>', sec, re.S).group(1)
theme_css = (THEME / 'assets' / 'theme.css').read_text(encoding='utf-8')
head_css = (THEME / 'assets' / 'crs-section-headings.css').read_text(encoding='utf-8')
icons = (ORDNER / 'lt-bdl-icon.liquid').read_text(encoding='utf-8')
schema = json.loads(re.search(r'\{% schema %\}(.*?)\{% endschema %\}', sec, re.S).group(1))
# Nutzen je Produkt: Default des Settings nutzen (handle: Wort: icon). NMN bekommt nie eines.
nutzen = {}
for zeile in next(x for x in schema['settings'] if x.get('id') == 'nutzen')['default'].split('\n'):
    t = [x.strip() for x in zeile.split(':')]
    if len(t) == 3 and t[0] != 'lifetime-nmn':
        nutzen[t[0]] = (t[1], t[2])
# NMN: Produktmerkmal statt Nutzen, ohne data-nutzen (zählt nicht zu den Nutzen-Wörtern der Kasse)
paare = ','.join(z.replace(' ', '') for z in next(x for x in schema['settings'] if x.get('id') == 'paare')['default'].split('\n'))
nmn_merkmal = next(x for x in schema['settings'] if x.get('id') == 'nmn_merkmal')['default']

def icon(name):
    d = re.search(r"when '%s' -%%\}\s*(<path[^\n]*/>)" % name, icons).group(1)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="1em" height="1em" '
            'fill="currentColor" aria-hidden="true" focusable="false">' + d + '</svg>')

st = tpl['settings']
r = [(st['menge_%d' % i], st['rabatt_%d' % i]) for i in (1, 2, 3) if st.get('rabatt_%d' % i, 0) > 0]
start = tpl['blocks'][tpl['block_order'][0]]['settings']['items'] if st.get('vorauswahl') and tpl.get('block_order') else ''
e = html.escape
geld = lambda c: ('%d,%02d €' % (c // 100, c % 100))
nach_handle = {p['handle']: p for p in produkte}
je_ab = dict(r)
plaetze = ''.join('<li class="lt-bdl__platz"><i></i><span>%s</span></li>' % ('−%d&nbsp;%%' % je_ab[i] if i in je_ab else '')
                  for i in range(1, max(je_ab) + 1))

karten = []
for h in [x.strip() for x in st['handles'].split(',')]:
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
  <button type="button" class="lt-bdl__bild" data-waehlen aria-pressed="false"><img src="%(bild)s&width=480" width="480" height="480" alt="%(titel)s" loading="lazy" data-bild><span class="lt-bdl__haken" aria-hidden="true">%(check)s</span><span class="lt-bdl__passt" data-passt hidden></span></button>
  <p class="lt-bdl__name">%(titel)s</p>
  %(nutzen)s
  <p class="lt-bdl__preis"><span data-preis>%(preis)s</span> <s data-alt></s></p>
  <p class="lt-bdl__grund" data-grund></p>
  %(groessen)s
  %(forschung)s
</li>''' % dict(id=p['id'], handle=e(p['handle']), titel=e(p['titel']), var=var, bild=e(p['bild']), check=icon('check'),
                groessen=groessen, preis=geld(p['varianten'][0]['preis']),
                nutzen=('<p class="lt-bdl__nutzen" data-nutzen="%s">%s<span>%s</span></p>' % (e(nutzen[h][0]), icon(nutzen[h][1]), e(nutzen[h][0]))) if h in nutzen else
                       ('<p class="lt-bdl__nutzen">%s<span>%s</span></p>' % (icon('flask'), e(nmn_merkmal))) if h == 'lifetime-nmn' else '',
                forschung='<p class="lt-bdl__forschung">Nur zu Forschungs- und Analysezwecken</p>' if h == 'lifetime-nmn' else ''))

sub = st.get('subheading', '')
seite = '''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Entwurf: Bundle-Seite minimal (%(r)s)</title>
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
<lt-bundle-bau class="lt-bdl" data-symbol="€" data-versand-kosten="490" data-versand-frei="4900" data-start="%(start)s" data-passt-text="%(passt_text)s" data-paare="%(paare)s" data-stufen="%(stufen_data)s">
  <div class="lt-bdl__wrap">
    <div class="lt-bdl__kopf">
      <div class="crs-heading-stack crs-heading-stack--align-left crs-heading-stack--headline-lg">
        <div class="crs-heading-stack__pair">
          <h1 class="crs-heading-stack__title">%(heading)s</h1>
          %(sub)s
        </div>
      </div>
    </div>
    <div class="lt-bdl__layout">
      <ul class="lt-bdl__grid">%(karten)s</ul>
      <aside class="lt-bdl__kasse is-leer" data-kasse aria-label="Deine Auswahl">
        <div class="lt-bdl__stand">
          <ol class="lt-bdl__plaetze" data-plaetze>%(plaetze)s</ol>
          <p class="lt-bdl__mein" data-mein></p>
          <p class="lt-bdl__zahl">
            <b class="lt-bdl__gesamt" data-gesamt></b>
            <s class="lt-bdl__statt" data-gesamt-alt></s>
          </p>
        </div>
        <p class="lt-bdl__status" data-status aria-live="polite"></p>
        <p class="lt-bdl__extra" data-extra hidden></p>
        <button type="button" class="lt-bdl__knopf" data-kaufen disabled>Zur Kasse</button>
        <p class="lt-bdl__sicher"><span data-versand></span>90 Tage Rückgabe</p>
        <p class="lt-bdl__fehler" data-fehler role="alert" hidden></p>
      </aside>
    </div>
  </div>
  <template data-icon-plus>%(plus)s</template>
  <script type="application/json" data-rabatt-ids>[%(ids)s, 0]</script>
</lt-bundle-bau>
<style>%(css)s</style>
<script>
%(js)s</script>
</body>
</html>
''' % dict(r=' / '.join('%d %% ab %d' % (pct, ab) for ab, pct in r), theme_css=theme_css, head_css=head_css, stufen_data=','.join('%d:%d' % x for x in r),
           start=e(start), heading=e(st.get('heading') or 'Stell dir dein Bundle zusammen'),
           sub=('<p class="crs-heading-stack__subtitle">%s</p>' % e(sub)) if sub else '',
           karten='\n'.join(karten), plaetze=plaetze, paare=e(paare), passt_text=e(next(x for x in schema['settings'] if x.get('id') == 'passt_text')['default']), plus=icon('plus'), ids=', '.join(str(p['id']) for p in produkte), css=css, js=js)
(SEITE / 'vorschau-minimal.html').write_text(seite, encoding='utf-8')
print('vorschau-minimal.html geschrieben,', len(karten), 'Produkte, Stufen', r, '· Vorauswahl:', start or 'keine')
