"""Přidá do AwtrixFont.h česká velká písmena: plné písmeno (5 řádků) + znaménko v řádku nad ním.
Sloty: Á Č Ď É Ě Í Ň Ó Ř Š Ť Ú Ů Ý Ž -> latin-1 kódy (některé nahrazují málo používané znaky)."""
import re, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from font import parse

ACUTE, CARON, RING = 0x20, 0x40, 0xA0   # ..#   .#.   #.#   (3 body široké, MSB vlevo)
# (slot, základní písmeno, znaménko, název)
CZ = [
    (0xC1, 'A', ACUTE, 'Aacute (cz)'), (0xC7, 'C', CARON, 'Ccaron (cz, nahrazuje Ccedilla)'),
    (0xD0, 'D', CARON, 'Dcaron (cz, nahrazuje Eth)'), (0xC9, 'E', ACUTE, 'Eacute (cz)'),
    (0xCB, 'E', CARON, 'Ecaron (cz, nahrazuje Edieresis)'), (0xCD, 'I', None, 'Iacute (cz)'),
    (0xD1, 'N', CARON, 'Ncaron (cz, nahrazuje Ntilde)'), (0xD3, 'O', ACUTE, 'Oacute (cz)'),
    (0xD2, 'R', CARON, 'Rcaron (cz, nahrazuje Ograve)'), (0xC5, 'S', CARON, 'Scaron (cz, nahrazuje Aring)'),
    (0xD5, 'T', CARON, 'Tcaron (cz, nahrazuje Otilde)'), (0xDA, 'U', ACUTE, 'Uacute (cz)'),
    (0xD9, 'U', RING, 'Uring (cz, nahrazuje Ugrave)'), (0xDD, 'Y', ACUTE, 'Yacute (cz)'),
    (0xCE, 'Z', CARON, 'Zcaron (cz, nahrazuje Icircumflex)'),
]

def main(path):
    src, bm, gl = parse(path)
    glyph_rows = [bm[g['off']:g['off'] + g['h']] for g in gl]
    for slot, base, mark, name in CZ:
        b = gl[ord(base) - 0x20]
        assert b['h'] == 5 and b['yo'] == -5, (base, b)
        letter = list(glyph_rows[ord(base) - 0x20])
        accent = 0x80 if base == 'I' else mark      # I je 1 bod široké: čárka nad ním
        i = slot - 0x20
        glyph_rows[i] = [accent] + letter
        gl[i].update(h=6, yo=-6, adv=b['adv'], w=b['w'], xo=b['xo'], name=f'0x{slot:02X} {name}')
    # znovu poskládat bitmapy a offsety
    out_bm, lines = [], []
    for i, (g, r) in enumerate(zip(gl, glyph_rows)):
        g['off'] = len(out_bm); out_bm.extend(r)
        lines.append('    ' + ', '.join(f'0x{x:02X}' for x in r) + (',' if r else '') + f'  /*[{i}] {g["name"]} */')
    bm_txt = 'const uint8_t AwtrixBitmaps[] PROGMEM = {\n' + '\n'.join(lines) + '\n};'
    gl_txt = 'const GFXglyph AwtrixFontGlyphs[] PROGMEM = {\n' + '\n'.join(
        f'    {{{g["off"]}, {g["w"]}, {g["h"]}, {g["adv"]}, {g["xo"]}, {g["yo"]}}}, /*[{i}] {g["name"]} */' for i, g in enumerate(gl)) + '\n};'
    src = re.sub(r'const uint8_t AwtrixBitmaps\[\]\s*PROGMEM\s*=\s*\{.*?\};', lambda m: bm_txt, src, flags=re.S)
    src = re.sub(r'const GFXglyph AwtrixFontGlyphs\[\]\s*PROGMEM\s*=\s*\{.*?\};', lambda m: gl_txt, src, flags=re.S)
    open(path, 'w', encoding='utf-8').write(src)
    print('hotovo, bajtů', len(out_bm))

main(sys.argv[1])
