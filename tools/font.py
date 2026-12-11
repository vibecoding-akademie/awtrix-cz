"""Načte a zapíše GFX font AwtrixFont.h (bitmapy + tabulka glyfů)."""
import re, sys

def parse(path):
    src = open(path, encoding='utf-8', errors='replace').read()
    bm_block = re.search(r'AwtrixBitmaps\[\]\s*PROGMEM\s*=\s*\{(.*?)\};', src, re.S).group(1)
    # odstranit komentáře, aby se nepočítaly hex čísla z nich
    bm_clean = re.sub(r'/\*.*?\*/', '', bm_block, flags=re.S)
    bitmaps = [int(x, 16) for x in re.findall(r'0x[0-9A-Fa-f]{2}', bm_clean)]
    gl_block = re.search(r'AwtrixFontGlyphs\[\]\s*PROGMEM\s*=\s*\{(.*?)\};', src, re.S).group(1)
    glyphs = []
    for m in re.finditer(r'\{\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*\}\s*,?\s*/\*(.*?)\*/', gl_block):
        off, w, h, adv, xo, yo = map(int, m.groups()[:6])
        glyphs.append(dict(off=off, w=w, h=h, adv=adv, xo=xo, yo=yo, name=m.group(7).strip()))
    return src, bitmaps, glyphs

def rows(bitmaps, g):
    """Glyf jako seznam řádků (každý řádek = bajt, MSB vlevo), jak to dělá tento font."""
    n = g['h']
    return bitmaps[g['off']:g['off'] + n]

def show(bitmaps, g, width=8):
    out = []
    for r in rows(bitmaps, g):
        out.append(''.join('#' if r & (0x80 >> i) else '.' for i in range(width)))
    return out

if __name__ == '__main__':
    src, bm, gl = parse(sys.argv[1])
    print('glyfů', len(gl), 'bajtů', len(bm))
    for code in [int(c, 16) for c in sys.argv[2:]]:
        g = gl[code - 0x20]
        print(hex(code), g['name'], {k: g[k] for k in ('w','h','adv','yo')})
        for line in show(bm, g): print('   ', line[:5])
