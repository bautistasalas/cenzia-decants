# Genera las gift cards sin código (1080 x 1080): python3 gen.py   -> gift-card-<monto>.png
import subprocess
MONTOS=[85000,100000,125000,150000,200000]
for m in MONTOS:
    txt='$'+f"{m:,}".replace(',','.')
    html=open('plantilla.html').read().replace('{{MONTO}}',txt)
    open(f'gift-card-{m}.html','w').write(html)
    subprocess.run(['node','render.js',f'gift-card-{m}.html',f'gift-card-{m}.png'],check=True)
