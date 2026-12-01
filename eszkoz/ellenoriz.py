#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Átadás előtti szövegellenőrzés.  python3 -I ellenoriz.py <fajl.json|.txt|.md|.html> [...]
✖ = így nem adható ki. A tartalmat ettől még olvasd át: a script csak a jelölt hibákat látja."""
import re, sys

SZAVAK = [(r'\[TBD', 'hiányzó adat: nem küldhető, nem posztolható'), (r'asztalos', 'függőben lévő szó'), (r'\S+@\S+\.\w', 'e-mail-cím: nincs megerősítve'),
          (r'\b(www\.|[\wáéíóöőúüű-]+\.(hu|com|eu)\b)', 'honlapcím: nincs megerősítve'),
          (r'bútorkész|bútort? (készít|gyárt)|növényvéd|permetez|öntözőrendszer', 'nem hirdetett munka'),
          (r'cégünk|szakértő csapat|forradalmi|prémium|mesterfok', 'nem a márka hangja'), (r'!\s*!', 'felkiáltójel-halmozás'),
          (r'Minta(:|, nem)', 'a minta szövege maradt benne')]
TEL = '+36 20 446 5640'
rossz = 0
for f in sys.argv[1:] or sys.exit(__doc__):
    t = open(f, encoding='utf-8').read()
    if f.endswith('.html'):
        t = re.sub(r'<(style|script).*?</\1>|<[^>]+>', ' ', t, flags=re.S)
    for m, miert in SZAVAK:
        for x in re.finditer(m, t, flags=re.I):
            rossz = 1
            print('✖ %s: „%s” – %s' % (f, t[max(0, x.start() - 15):x.end() + 15].replace('\n', ' ').strip(), miert))
    for x in re.findall(r'(?:\+36|\b06)[\d\s/-]{8,}\d', t):
        if x.strip() != TEL:
            print('? %s: „%s” – más telefonszám vagy írásmód; a márkáé: %s' % (f, x.strip(), TEL))
print('rendben' if not rossz else 'javítandó')
sys.exit(rossz)
