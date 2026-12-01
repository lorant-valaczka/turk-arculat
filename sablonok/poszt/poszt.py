#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Türk Kert és Türk Műhely – social posztok kitöltése.

Futtatás (ebből a mappából):  python3 -I poszt.py tartalom/<nev>.json [...]      (Python 3.9, külső csomag nélkül)
Kimenet: ki/<nev>.html, ki/<nev>.png (1080 × 1350), ki/<nev>.txt (kísérőszöveg).
Hiba (hiányzó mező, túl hosszú szöveg, túlfutás): nem készül PNG, a kilépési kód 1.
[TBD…] helyőrző: a kép elkészül, de ki/<nev>.VAZLAT.png néven, nem posztolható.
Útvonalak: ha a script mellett van utak.json, az felülírja az ALAP_UTAK sorait (leírás: KITOLTES.md).
"""
import glob, html, json, os, re, subprocess, sys, urllib.parse

ITT = os.path.dirname(os.path.abspath(__file__))
KI = os.path.join(ITT, 'ki')
# minden külső fájl helye; a script mappájához képest vagy abszolút úttal
ALAP_UTAK = {
    'tokenek': '../../alap/tokens-vazlat.json',
    'stilus': '../../alap/tokens.css',
    'logo': '../../alap/logocsomag/svg/logo',
    'minta': '../../alap/minta',
    'betuk': '',                                        # üres: a betűk a stílusfájl saját hivatkozásai szerint
    'negyzet': '../../alap/negyzet',
}


def utak():
    u, f = dict(ALAP_UTAK), os.path.join(ITT, 'utak.json')
    if os.path.exists(f):
        sajat = json.load(open(f, encoding='utf-8'))
        rossz = sorted(set(sajat) - set(u))
        if rossz:
            sys.exit('utak.json, ismeretlen kulcs: %s (lehet: %s)' % (', '.join(rossz), ', '.join(u)))
        u.update(sajat)
    u = {k: os.path.normpath(os.path.join(ITT, v)) if v else '' for k, v in u.items()}
    hiany = ['%s: %s' % (k, v) for k, v in u.items() if v and not os.path.exists(v)]
    if hiany:
        sys.exit('Nincs meg (utak.json vagy ALAP_UTAK):\n   ' + '\n   '.join(hiany))
    return u


UT = utak()


def hiv(kulcs, fajl=''):
    """A fájl hivatkozása a ki/ mappában álló lapból."""
    f = os.path.join(UT[kulcs], fajl) if fajl else UT[kulcs]
    if not os.path.exists(f):
        sys.exit('Nincs ilyen fájl (%s): %s' % (kulcs, f))
    return urllib.parse.quote(os.path.relpath(f, KI).replace(os.sep, '/'))


TOK = json.load(open(UT['tokenek'], encoding='utf-8'))
SEMA = json.load(open(os.path.join(ITT, 'sablonok', 'sablonok.json'), encoding='utf-8'))
K = 3                      # 1080 px-es poszt = 360 px-es telefonkép háromszorosa
LEGKISEBB = 11 * K
MOD = {'kert': 'vilagos', 'muhely': 'sotet', 'kozos': 'vilagos'}
LOGO = {'kert': ('szines', 'papir'), 'muhely': ('sotet-alapon', 'fold')}   # (a felületen, a márkaszínű sávon)
UJ = {'uj-nev', 'kesz-munka', 'elotte-kesz', 'szolgaltatas', 'szezon', 'rovid-hir'}   # a felirat alatt térköz (poszt.css, .uj)


def esc(s):
    t = re.sub(r'(?<![\w-])(a|az|és|egy|is|s|ha) ', '\\1\u00a0', html.escape(str(s)), flags=re.I)  # rövid szó nem marad a sor végén
    t = re.sub(r'Türk (Kert|Műhely)', 'Türk\u00a0\\1', t)                                                        # a márkanév nem törik
    return re.sub(r'(\[TBD[^\]]*\])', r'<span class="tbd">\1</span>', t)


def valtozok():
    """--p-* változók: a webes tokenek háromszorosa."""
    web = TOK['betu']['skala']['web']
    c, sz = web['cimek'], web['szoveg']
    v = {}
    for n in ('xs', 's', 'm', 'l'):
        v[n], v[n + '-lh'] = '%dpx' % (sz[n]['px'] * K), '%dpx' % (sz[n]['sorkoz_px'] * K)
    for n, px in TOK['ter']['skala'].items():
        v['ter-' + n] = '%dpx' % (px * K)
    # a ter-24 (96) a telefonon túl széles lenne: a poszt oldalmargója 24 px × 3
    v['ter-24'] = v['ter-6']
    v['ter-12'] = '%dpx' % (TOK['ter']['skala']['4'] * K)
    v['ter-8'] = '%dpx' % (TOK['ter']['skala']['3'] * K)
    v['ter-6'] = '%dpx' % (TOK['ter']['skala']['3'] * K)
    v['minta'] = '%dpx' % round(TOK['minta']['csempe_egyseg'] * TOK['minta']['web_px_per_egyseg']['legkisebb'] * K)
    v.update({'kep-min': '400px', 'lepes-min': '260px', 'minta-min': '240px', 'szam': '48px', 'cimke': '300px', 'logo': '60px',
              'par-min': '380px', 'minta-min-uj': '216px'})
    # címlépcsők: csak a skála értékei (asztali h1, h2; mobil h1, h2), háromszorozva
    lep = []
    for n, m in (('h1', 'asztali'), ('h2', 'asztali'), ('h1', 'mobil'), ('h2', 'mobil')):
        e = c[n]
        lep.append([e[m + '_px'] * K, e['suly'], e['mobil_sorkoz'] if m == 'mobil' else e['sorkoz'], TRACK[n]])
    return ':root{' + ''.join('--p-%s:%s;' % i for i in v.items()) + '}', lep


css = open(UT['stilus'], encoding='utf-8').read()
TRACK = {n: re.search(r'--%s-t:([^;]+);' % n, css).group(1) for n in ('h1', 'h2')}


def stilus():
    """A tokenek CSS-e; ha a betűk helye külön meg van adva, beágyazva, a betűhivatkozások átírásával."""
    if not UT['betuk']:
        return '<link rel="stylesheet" href="%s"><style>' % hiv('stilus')
    return '<style>%s</style><style>' % re.sub(r'url\(fonts/([^)]+)\)', lambda m: 'url(%s)' % hiv('betuk', m.group(1)), css)


def ellenoriz(d, alap):
    hibak = []
    s = SEMA.get(d.get('sablon'))
    if not s or 'mezok' not in s:
        return ['ismeretlen sablon: %s' % d.get('sablon')]
    if d.get('marka') not in s['markak']:
        hibak.append('marka: %s lehet' % ' vagy '.join(s['markak']))
    m = d.get('mezok', {})
    for n in m:
        if n not in s['mezok']:
            hibak.append('ismeretlen mező: ' + n)
    for n, r in s['mezok'].items():
        e = m.get(n)
        if not e:
            if r['kotelezo']:
                hibak.append('hiányzik: ' + n)
            continue
        if 'sorok' in r:
            felso = r['fotoval_max'] if d.get('kepek') else r['sorok'][1]
            if not isinstance(e, list) or not r['sorok'][0] <= len(e) <= felso:
                hibak.append('%s: %d–%d sor kell%s' % (n, r['sorok'][0], felso, ' (fotóval)' if d.get('kepek') else ''))
                continue
            for x in e:
                if len(str(x)) > r['ertek_max']:
                    hibak.append('%s %d/%d: %s' % (n, len(str(x)), r['ertek_max'], x))
        elif 'lista' in r:
            if not r['lista'][0] <= len(e) <= r['lista'][1]:
                hibak.append('%s: %d–%d tétel kell, most %d' % (n, r['lista'][0], r['lista'][1], len(e)))
            for c, x in e:
                if len(c) > r['cimke_max']:
                    hibak.append('%s címke %d/%d: %s' % (n, len(c), r['cimke_max'], c))
                if len(x) > r['ertek_max']:
                    hibak.append('%s érték %d/%d: %s' % (n, len(x), r['ertek_max'], x))
        elif not isinstance(e, str):
            hibak.append('%s: szöveg kell' % n)
        elif len(e) > r['max']:
            hibak.append('%s %d/%d karakter: %s' % (n, len(e), r['max'], e))
    kepek = d.get('kepek', [])
    if not s['kepek'][0] <= len(kepek) <= s['kepek'][1]:
        hibak.append('kepek: %d–%d kell, most %d' % (s['kepek'][0], s['kepek'][1], len(kepek)))
    for k in kepek:
        if not os.path.exists(os.path.join(alap, 'kepek', k['fajl'])):
            hibak.append('nincs ilyen kép: kepek/' + k['fajl'])
        f = k.get('felirat', '')
        if s['kep_felirat'] and not f:
            hibak.append('hiányzik a kép felirata: ' + k['fajl'])
        if len(f) > s['kep_felirat']:
            hibak.append('képfelirat %d/%d karakter: %s' % (len(f), s['kep_felirat'], f))
    ks = d.get('kisero', {})
    if len(ks.get('szoveg', '')) > SEMA['kisero']['max']:
        hibak.append('kísérőszöveg %d/%d' % (len(ks['szoveg']), SEMA['kisero']['max']))
    if len(ks.get('hashtag', [])) > SEMA['kisero']['hashtag_max']:
        hibak.append('legfeljebb %d hashtag' % SEMA['kisero']['hashtag_max'])
    return hibak


def kep(k):
    return '<img src="../kepek/%s" alt="%s" style="object-position:%s">' % (
        html.escape(k['fajl']), html.escape(k.get('alt', '')), html.escape(k.get('fokusz', '50% 50%')))


def logo(d, hely):
    szin = LOGO[d['marka']][hely]
    return '<img class="logo" alt="Türk %s" src="%s">' % (
        {'kert': 'Kert', 'muhely': 'Műhely'}[d['marka']], hiv('logo', 'turk-%s-vizszintes-kicsi-%s.svg' % (d['marka'], szin)))


def mintas(d):
    return '<div class="mintas" style="background-image:url(%s)"></div>' % hiv('minta', 'turk-minta-%s-%s-finom.svg' % (d['marka'], MOD[d['marka']]))


def allashirdetes(d):
    m = d['mezok']
    fej = '<p class="felirat">%s</p><h1 class="cim">%s</h1>' % (esc(m['felirat']), esc(m['munkakor']))
    tenyek = '<dl class="tenyek%s">%s</dl>' % (' suru' if len(m['tenyek']) > 3 else '', ''.join(
        '<div class="teny"><dt>%s</dt><dd>%s</dd></div>' % (esc(c), esc(e)) for c, e in m['tenyek']))
    sav = '<div class="sav"><div><p class="hivas">%s</p><p class="telefon">%s</p></div>%s</div>' % (
        esc(m['hivas']), esc(m['telefon']), logo(d, 1))
    if d.get('kepek'):
        return '<div class="kepsav">%s</div><div class="torzs">%s%s</div>%s' % (kep(d['kepek'][0]), fej, tenyek, sav)
    return mintas(d) + '<div class="torzs">%s%s</div>%s' % (fej, tenyek, sav)


def igy_keszult(d):
    m, ks = d['mezok'], d['kepek']
    l = ''.join('<figure class="lepes"><div class="keret">%s</div><figcaption><b>%d</b><span>%s</span></figcaption></figure>' % (
        kep(k), i + 1, esc(k['felirat'])) for i, k in enumerate(ks))
    return ('<div class="lepesek n%d">%s</div><div class="torzs"><p class="felirat">%s</p><h1 class="cim">%s</h1>'
            '<div class="lab">%s<span>%s</span></div></div>') % (
        len(ks), l, esc(m['felirat']), esc(m['cim']), logo(d, 0), esc(m.get('hely', '')))


def sav(d):
    m = d['mezok']
    return '<div class="sav"><div><p class="hivas">%s</p><p class="telefon">%s</p></div>%s</div>' % (
        esc(m['hivas']), esc(m['telefon']), logo(d, 1))


def felul(d):
    if d.get('kepek'):
        return '<div class="kepsav">%s</div>' % kep(d['kepek'][0])
    return mintas(d)


def lab(d, szoveg):
    return '<div class="lab">%s<span>%s</span></div>' % (logo(d, 0), esc(szoveg or ''))


def fejlec(d, cim='cim'):
    return '<p class="felirat">%s</p><h1 class="cim">%s</h1>' % (esc(d['mezok']['felirat']), esc(d['mezok'][cim]))


def uj_nev(d):
    m = d['mezok']
    n = ''.join('<img alt="Türk %s" src="%s">' % (c, hiv('negyzet', 'turk-%s-negyzet.svg' % k)) for k, c in (('kert', 'Kert'), ('muhely', 'Műhely')))
    return '<div class="negyzetek">%s</div><div class="hir"><div>%s%s</div>%s</div>' % (
        n, fejlec(d), '<p class="mondat">%s</p>' % esc(m['mondat']) if m.get('mondat') else '',
        '<p class="telefon">%s</p>' % esc(m['telefon']) if m.get('telefon') else '')


def kesz_munka(d):
    return felul(d) + '<div class="torzs">%s%s</div>' % (fejlec(d), lab(d, d['mezok'].get('hely')))


def elotte_kesz(d):
    par = ''.join('<figure class="allapot">%s<figcaption>%s</figcaption></figure>' % (kep(k), c)
                  for k, c in zip(d['kepek'], ('Előtte', 'Kész')))
    return '<div class="par">%s</div><div class="torzs">%s%s</div>' % (par, fejlec(d), lab(d, d['mezok'].get('hely')))


def szolgaltatas(d):
    t = ''.join('<li class="tetel">%s</li>' % esc(x) for x in d['mezok']['tetelek'])
    return felul(d) + '<div class="torzs">%s<ul class="tetelek">%s</ul></div>%s' % (fejlec(d), t, sav(d))


def szezon(d):
    return felul(d) + '<div class="torzs">%s<p class="mikor">%s</p></div>%s' % (fejlec(d), esc(d['mezok']['mikor']), sav(d))


def rovid_hir(d):
    return '<div class="hir"><div>%s</div>%s</div>' % (fejlec(d, 'szoveg'), lab(d, d['mezok'].get('telefon')))


SABLON = {'allashirdetes': allashirdetes, 'igy-keszult': igy_keszult, 'uj-nev': uj_nev, 'kesz-munka': kesz_munka,
          'elotte-kesz': elotte_kesz, 'szolgaltatas': szolgaltatas, 'szezon': szezon, 'rovid-hir': rovid_hir}
# legnagyobb címlépcső: álláshirdetésnél a 144, így készültnél a 84 (4 képnél a 66)
ELSO = {'allashirdetes': 0, 'igy-keszult': 2, 'uj-nev': 1, 'kesz-munka': 1, 'elotte-kesz': 2, 'szolgaltatas': 1, 'szezon': 0, 'rovid-hir': 0}
# hány sor lehet a cím: 108 px-től · alatta · a legkisebb lépcsőn
SOROK = {'rovid-hir': (4, 5, 6)}


def ELSO_LEP(d):
    return 3 if len(d.get('kepek', [])) == 4 else ELSO[d['sablon']]


JS = """
addEventListener('load',async()=>{await Promise.all(['360 40px Aleo','400 40px Allo','700 40px Allo'].map(f=>document.fonts.load(f,'őű')));await document.fonts.ready;
const L=%s,S=%s,r=document.documentElement,p=document.querySelector('.poszt'),c=document.querySelector('.cim');let jo=-1;
const belul=()=>{const b=p.getBoundingClientRect();if(p.scrollHeight>1350||p.scrollWidth>1080)return 'a tartalom túlfut a kereten';
 for(const e of p.querySelectorAll('.cim,.felirat,.teny dt,.teny dd,figcaption,.telefon,.hivas,.lab,.mondat,.mikor,.tetel')){
  if(e.scrollWidth>e.clientWidth+1)return 'túl hosszú szó: '+e.textContent.trim();
  const q=e.getBoundingClientRect();if(q.bottom>b.bottom||q.right>b.right||q.top<0)return 'kilóg: '+e.textContent.trim()}
 const s=document.querySelector('.sav');if(s){const k=s.children;if(k[1].getBoundingClientRect().left-k[0].getBoundingClientRect().right<36)return 'a telefonszám a logóba ér'}
 const l=document.querySelector('.lab');if(l){const k=l.children;if(k[1].textContent&&k[1].getBoundingClientRect().left-k[0].getBoundingClientRect().right<36)return 'a lábléc szövege a logóba ér'}
 return ''};
let h='';for(let i=0;i<L.length;i++){const[s,w,lh,t]=L[i];r.style.setProperty('--p-cim-s',s+'px');r.style.setProperty('--p-cim-w',w);
 r.style.setProperty('--p-cim-lh',lh);r.style.setProperty('--p-cim-t',t);h=belul();
 const sorok=Math.round(c.getBoundingClientRect().height/(s*lh));
 if(!h&&(sorok<=(s>=108?S[0]:S[1])||(i==L.length-1&&sorok<=S[2]))){jo=i;break}
 if(!h)h='a cím '+sorok+' sor a legkisebb méreten'}
let min=1e9;for(const e of p.querySelectorAll('*'))if([...e.childNodes].some(n=>n.nodeType==3&&n.data.trim()))min=Math.min(min,parseFloat(getComputedStyle(e).fontSize));
for(const i of document.images)if(!i.naturalWidth)h='nem tölt be: '+i.getAttribute('src');
if(!document.fonts.check('40px Aleo')||!document.fonts.check('40px Allo'))h='nem tölt be a betű';
r.dataset.meres=JSON.stringify({hiba:jo<0||h?h:'',cim:jo<0?0:L[jo][0],lep:jo,min});});
"""


def chrome():
    """Az első megtalált böngésző: előbb a fej nélküli Chromium, utána a teljes; egy helyen belül a legújabb."""
    helyek = ('/opt/pw-browsers', '~/.cache/ms-playwright', '~/Library/Caches/ms-playwright')   # Claude-app · Linux, WSL · Mac
    fajtak = ('chromium_headless_shell-*/*/chrome-headless-shell', 'chromium_headless_shell-*/*/headless_shell',
              'chromium-*/chrome-linux*/chrome')
    for fajta in fajtak:
        for hely in helyek:
            k = [x for x in glob.glob(os.path.join(os.path.expanduser(hely), fajta)) if os.access(x, os.X_OK)]
            if k:
                return max(k, key=lambda x: int((re.search(r'-(\d+)/', x) or [0, 0])[1]))
    if os.access('/usr/bin/google-chrome', os.X_OK):
        return '/usr/bin/google-chrome'
    sys.exit('Nincs Chromium. Keresett helyek: %s, /usr/bin/google-chrome' % ', '.join(helyek))


def parancs():
    c = chrome()
    p = [c, '--allow-file-access-from-files']
    if 'headless' not in os.path.basename(c):
        p.append('--headless')
    if hasattr(os, 'geteuid') and os.geteuid() == 0:     # rootként a Chromium másként nem indul; csak helyi lapot nyit
        p.append('--no-sandbox')
    return p


HIBA = ['']                # a böngésző utolsó hibasora, ha a lap nem futott le


def futtat(url, *a):
    r = subprocess.run(parancs() + ['--hide-scrollbars', '--force-device-scale-factor=1', '--window-size=1080,1350',
                                    '--virtual-time-budget=5000'] + list(a) + [url], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    HIBA[0] = r.stderr.decode('utf-8', 'replace').strip().split('\n')[-1]
    return r.stdout.decode('utf-8', 'replace')


def keszit(ut):
    nev = os.path.splitext(os.path.basename(ut))[0]
    d = json.load(open(ut, encoding='utf-8'))
    hibak = ellenoriz(d, ITT)
    if not nev.startswith(('minta-', 'proba-')) and re.search(r'\bMinta(:|, nem)', json.dumps(d, ensure_ascii=False)):
        hibak.append('mintaszöveg maradt benne („Minta: …” vagy „Minta, nem …”)')
    os.makedirs(KI, exist_ok=True)
    ki = os.path.join(KI, nev)
    for v in ('.png', '.VAZLAT.png', '.html', '.txt'):
        if os.path.exists(ki + v):
            os.remove(ki + v)
    if hibak:
        print('✖ %s\n   %s' % (nev, '\n   '.join(hibak)))
        return False
    vz, lep = valtozok()
    h = ('<!doctype html><html lang="hu"><meta charset="utf-8"><title>%s</title>'
         '%s%s</style><link rel="stylesheet" href="../sablonok/poszt.css">'
         '<body data-marka="%s" data-mod="%s"><main class="poszt%s">%s</main><script>%s</script></body></html>') % (
        html.escape(nev), stilus(), vz, d['marka'], MOD[d['marka']], ' uj' if d['sablon'] in UJ else '', SABLON[d['sablon']](d), JS % (json.dumps(lep[ELSO_LEP(d):]), json.dumps(SOROK.get(d['sablon'], (1, 2, 3)))))
    open(ki + '.html', 'w', encoding='utf-8').write(h)
    lap = 'file://' + urllib.parse.quote(ki + '.html')
    mm = None
    for _ in range(4):                     # a fej nélküli Chromium néha a betöltés előtt adja vissza a lapot
        mm = re.search(r'data-meres="([^"]*)"', futtat(lap, '--dump-dom'))
        if mm:
            break
    me = json.loads(html.unescape(mm.group(1))) if mm else {'hiba': 'a lap négyszer sem futott le (%s)' % HIBA[0], 'cim': 0, 'min': 0}
    if not me['hiba'] and me['min'] < LEGKISEBB:
        me['hiba'] = 'túl kicsi szöveg: %s px' % me['min']
    if me['hiba']:
        print('✖ %s\n   %s' % (nev, me['hiba']))
        return False
    # a mért címlépcső a lapba égetve, script nélkül: a kép nem függ az időzítéstől
    e = lep[ELSO_LEP(d):][me['lep']]
    h = re.sub(r'<script>.*?</script>', '', h, flags=re.S).replace(
        vz + '</style>', vz + ':root{--p-cim-s:%spx;--p-cim-w:%s;--p-cim-lh:%s;--p-cim-t:%s}</style>' % tuple(e), 1)
    open(ki + '.html', 'w', encoding='utf-8').write(h)
    vazlat = '[TBD' in h
    png = ki + ('.VAZLAT.png' if vazlat else '.png')
    futtat(lap, '--screenshot=' + png)
    if not os.path.exists(png):
        print('✖ %s\n   nem készült kép (%s)' % (nev, HIBA[0]))
        return False
    ks = d.get('kisero')
    if ks:
        open(ki + '.txt', 'w', encoding='utf-8').write(ks['szoveg'] + '\n\n' + ' '.join(ks.get('hashtag', [])) + '\n')
    print('✔ %s · cím %s px · legkisebb szöveg %s px (telefonon %.1f)%s' % (nev, me['cim'], me['min'], me['min'] / K, ' · VÁZLAT: [TBD] van benne' if vazlat else ''))
    return True


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(0 if all([keszit(a) for a in sys.argv[1:]]) else 1)
