#!/usr/bin/env python3
"""Turn the merchant codes in index.html into the two QR images the site shows.

Run from the repo root:  python3 scripts/make-qr.py
It reads PAY.mtn.code and PAY.airtel.code, writes mtn-qr.png and airtel-qr.png.
The QR holds the code itself, so a phone camera reads it and the customer pays to
the right merchant without typing anything.
"""
import re, sys
import qrcode

html = open('index.html', encoding='utf-8').read()

def code_for(net):
    m = re.search(net + r"\s*:\s*\{[^}]*code\s*:\s*'([^']*)'", html, re.S)
    return (m.group(1) if m else '').strip()

made = []
for net, out in (('mtn', 'mtn-qr.png'), ('airtel', 'airtel-qr.png')):
    code = code_for(net)
    if not code:
        print(f'  {net}: no code set, skipping {out}')
        continue
    qr = qrcode.QRCode(version=None, box_size=10, border=2,
                       error_correction=qrcode.constants.ERROR_CORRECT_M)
    qr.add_data(code)
    qr.make(fit=True)
    img = qr.make_image(fill_color='#23180f', back_color='white').convert('RGB')
    img.save(out)
    made.append(out)
    print(f'  {net}: {out} written for code {code}')

if not made:
    print('  nothing to make yet: set a merchant code first')
