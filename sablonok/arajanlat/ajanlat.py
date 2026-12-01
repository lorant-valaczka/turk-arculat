#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Türk Kert és Türk Műhely – árajánlat kitöltése.

Futtatás (ebből a mappából):  python3 -I ajanlat.py tartalom/<nev>.json [...]
Kimenet: ki/<nev>.html (egy fájl, betű és logó beágyazva; böngészőből is nyomtatható) és ki/<nev>.pdf (A4).
A végösszeget a script számolja. Hiányzó mező, rossz ár vagy dátum: hiba, nem készül fájl.
[TBD…] a tartalomban: a fájl .VAZLAT nevet kap, nem küldhető.
Az ajánlatadó adatai egy helyen: kiallito.json. Értékek: a brandbook tokens.css-e és tokens-vazlat.json-ja.
"""
import base64, glob, html, json, os, re, subprocess, sys, tempfile
from datetime import date

ITT = os.path.dirname(os.path.abspath(__file__))
BB = os.path.join(ITT, '..', '..', 'alap')
NB = ' '
HONAP = 'január február március április május június július augusztus szeptember október november december'.split()
KOTELEZO = ('marka', 'szam', 'targy', 'kelt', 'ervenyes', 'megrendelo', 'bevezeto', 'tetelek', 'feltetelek')
NEV = {'kert': 'Türk Kert', 'muhely': 'Türk Műhely'}


def olvas(p, mod='r'):
    with open(p, mod, **({} if 'b' in mod else {'encoding': 'utf-8'})) as f:
        return f.read()


def b64(p):
    return base64.b64encode(olvas(p, 'rb')).decode()


def esc(s):
    t = re.sub(r'(?<![\w-])(a|az|és|egy|is|s|ha|kb\.) ', '\\1' + NB, html.escape(str(s)), flags=re.I)
    t = re.sub(r'(\d) (?=[a-záéíóöőúüű])', '\\1' + NB, t)
    t = re.sub(r' ([×/]) ', NB + '\\1' + NB, t)
    return re.sub(r'(\[TBD[^\]]*\])', r'<span class="tbd">\1</span>', t)


def ft(n):
    return '{:,}'.format(n).replace(',', NB) + NB + 'Ft'


def datum(s, rag=''):
    d = date.fromisoformat(s)
    return '%d. %s %d.' % (d.year, HONAP[d.month - 1], d.day) if not rag else '%d. %s %d-%s' % (d.year, HONAP[d.month - 1], d.day, rag)


def hibak(d):
    h = ['hiányzó mező: ' + k for k in KOTELEZO if not d.get(k)]
    if h:
        return h
    if d['marka'] not in NEV:
        h.append('marka: kert vagy muhely lehet')
    for k in ('kelt', 'ervenyes'):
        try:
            date.fromisoformat(d[k])
        except ValueError:
            h.append('%s: ÉÉÉÉ-HH-NN alak kell' % k)
    if not h and d['ervenyes'] <= d['kelt']:
        h.append('ervenyes: a kelt utáni nap kell')
    if not d['megrendelo'].get('nev'):
        h.append('megrendelo.nev hiányzik')
    for i, t in enumerate(d['tetelek'], 1):
        if not t.get('nev'):
            h.append('%d. tétel: nev hiányzik' % i)
        if type(t.get('ar')) is not int or t['ar'] < 0:
            h.append('%d. tétel: az ar egész forint, idézőjel és szóköz nélkül' % i)
    for i, f in enumerate(d['feltetelek'], 1):
        if not (f.get('cim') and f.get('szoveg')):
            h.append('%d. feltétel: cim és szoveg kell' % i)
    return h


def lap(d, k):
    m = d['marka']
    css = olvas(os.path.join(BB, 'tokens.css'))
    css = re.sub(r'@font-face\{[^}]*url\([^}]*\}\n?', '', css)
    f = os.path.join(BB, 'fonts')
    betu = ("@font-face{font-family:'Aleo';font-weight:100 900;src:url(data:font/ttf;base64,%s)}"
            "@font-face{font-family:'Allo';font-weight:100 900;src:url(data:font/woff2;base64,%s)}"
            % (b64(os.path.join(f, 'Aleo-wght.ttf')), b64(os.path.join(f, 'AlloVariable.woff2'))))
    logo = olvas(os.path.join(BB, 'logocsomag', 'svg', 'logo', 'turk-%s-vizszintes-kicsi-szines.svg' % m))
    vb = lambda x: float(re.search(r'viewBox="\S+ \S+ (\S+) ', x).group(1))
    kertlogo = olvas(os.path.join(BB, 'logocsomag', 'svg', 'logo', 'turk-kert-vizszintes-kicsi-szines.svg'))
    szel = 56 * vb(logo) / vb(kertlogo)   # a két név betűje egyforma nagy; a Kert 56 mm (brandbook 8.5)
    logo = re.sub(r'<\?xml.*?\?>|<title>.*?</title>', '', logo, flags=re.S)
    web = k['web'][m]
    fej = ''.join('<div%s>%s</div>' % (c, esc(v)) for c, v in (
        (' class="nev"', k['nev']), ('', ' · '.join(x for x in (k.get('titulus'), k['terulet']) if x)), (' class="tel"', k['telefon']),
        ('', ' · '.join(x for x in (k.get('email'), web) if x))) if v)
    kiall = ''.join('<div%s>%s</div>' % (c, esc(v)) for c, v in (
        (' class="er"', k['jogi_nev']), ('', k['cim']), ('', 'Adószám: ' + k['adoszam'])))
    megr = d['megrendelo']
    vevo = '<div class="er">%s</div>' % esc(megr['nev']) + ''.join('<div>%s</div>' % esc(megr[x]) for x in ('cim', 'adoszam', 'elerhetoseg') if megr.get(x))
    tet = ''.join('<tr><td class="sz">%d</td><td><div class="er">%s</div>%s</td><td class="ar">%s</td></tr>' % (
        i, esc(t['nev']), '<div class="le">%s</div>' % esc(t['leiras']) if t.get('leiras') else '', ft(t['ar'])) for i, t in enumerate(d['tetelek'], 1))
    ossz = sum(t['ar'] for t in d['tetelek'])
    fel = ''.join('<div class="f"><dt>%s</dt><dd>%s</dd></div>' % (esc(x['cim']), esc(x['szoveg'])) for x in d['feltetelek'])
    proba = '<div class="proba">Minta, nem ajánlat</div>' if d.get('minta') else ''
    return '''<!doctype html><html lang="hu" data-marka="%s"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width"><title>Árajánlat %s · %s</title><style>%s
%s
%s
@page{@bottom-left{content:"%s · Árajánlat %s"}@bottom-right{content:counter(page) " / " counter(pages)}}
</style></head><body><main>
<header><div class="logo" style="--logo:%.1fmm">%s</div><address>%s</address></header>
%s<h1>Árajánlat</h1><p class="targy">%s</p>
<section class="adat"><div><b>Ajánlatadó</b>%s</div><div><b>Megrendelő</b>%s</div>
<div><b>Ajánlat</b><dl><dt>Száma</dt><dd>%s</dd><dt>Kelt</dt><dd>%s</dd><dt>Érvényes</dt><dd>%s</dd></dl></div></section>
<p class="bev">%s</p>
<table><thead><tr><th></th><th>Megnevezés</th><th class="ar">Ár</th></tr></thead><tbody>%s</tbody></table>
<section class="ossz"><div><span>Fizetendő végösszeg</span><strong>%s</strong></div><p>%s</p></section>
<section class="fel"><h2>Feltételek</h2><dl>%s</dl></section>
<section class="alair"><div>Ajánlatadó</div><div>Megrendelő (elfogadás, dátum)</div></section>
</main></body></html>''' % (m, esc(d['szam']), NEV[m], betu, css, olvas(os.path.join(ITT, 'ajanlat.css')), NEV[m], d['szam'].replace('"', ''),
        szel, logo, fej, proba, esc(d['targy']), kiall, vevo, esc(d['szam']), datum(d['kelt']), datum(d['ervenyes'], 'ig'), esc(d['bevezeto']), tet, ft(ossz),
        esc(d.get('afa') or k['afa']), fel)


def chrome():
    """A fej nélküli Chromium helye: Claude-app kódfuttató, Linux, Mac. Ha nincs, None."""
    k = []
    for m in ('/opt/pw-browsers/chromium_headless_shell-*/*/*headless*shell*', '/opt/pw-browsers/chromium-*/*/chrome',
              '~/.cache/ms-playwright/chromium_headless_shell-*/*/*headless*shell*',
              '~/Library/Caches/ms-playwright/chromium_headless_shell-*/*/*headless*shell*',
              '~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome', '/usr/bin/google-chrome', '/usr/bin/chromium'):
        t = [x for x in sorted(glob.glob(os.path.expanduser(m))) if os.path.isfile(x) and os.access(x, os.X_OK)]
        if t:
            return t[-1]
    return None


# a teljes Chromium magától ablakot nyitna; rootként csak --no-sandbox mellett indul
ALAP = ['--headless'] + (['--no-sandbox'] if hasattr(os, 'geteuid') and os.geteuid() == 0 else [])


def main():
    k = json.loads(olvas(os.path.join(ITT, 'kiallito.json')))
    b = chrome()
    bin_ = [b] if b else []
    rossz = 0
    for p in sys.argv[1:]:
        d = json.loads(olvas(p))
        h = hibak(d)
        nev = os.path.splitext(os.path.basename(p))[0]
        if h:
            rossz = 1
            print('HIBA', nev, *h, sep='\n  ')
            continue
        o = lap(d, k)
        ki = os.path.join(ITT, 'ki', nev + ('.VAZLAT' if 'class="tbd"' in o else ''))
        open(ki + '.html', 'w', encoding='utf-8').write(o)
        if bin_:
            subprocess.run([bin_[-1], *ALAP, '--no-pdf-header-footer', '--virtual-time-budget=5000', '--print-to-pdf=' + ki + '.pdf', 'file://' + os.path.abspath(ki + '.html')],
                           stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL, check=True)
        else:
            print('nincs Chromium: a HTML-t böngészőből nyomtasd PDF-be')
        print('kész', ki, ft(sum(t['ar'] for t in d['tetelek'])))
    sys.exit(rossz)


main()
