#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HTML-lap képpé vagy PDF-fé.  python3 -I render.py lap.html ki.png [szélesség magasság]   |   python3 -I render.py lap.html ki.pdf"""
import glob, os, subprocess, sys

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

if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    be, ki = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    w, h = (sys.argv[3:5] + ['1080', '1350'][len(sys.argv[3:5]):])
    b = chrome()
    if not b:
        sys.exit('Nincs Chromium ezen a gépen.')
    a = ['--print-to-pdf=' + ki, '--no-pdf-header-footer'] if ki.endswith('.pdf') else ['--screenshot=' + ki, '--window-size=%s,%s' % (w, h)]
    if os.path.exists(ki):
        os.remove(ki)
    subprocess.run([b, '--hide-scrollbars', '--allow-file-access-from-files', '--virtual-time-budget=5000'] + ALAP + a + ['file://' + be],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    sys.exit(0 if os.path.exists(ki) else 'Nem készült fájl.')
