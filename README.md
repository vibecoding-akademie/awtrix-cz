# AWTRIX 3 s češtinou (Ulanzi TC001)

Upravený firmware [AWTRIX 3](https://github.com/Blueforcer/awtrix3) od Blueforcera pro pixelové hodiny Ulanzi TC001. Přidává **česká písmena s háčky a čárkami** a bere aktualizace z tohoto repozitáře.

Vychází z AWTRIX 3 verze **0.98**. Všechny zásluhy za AWTRIX patří [Blueforcerovi](https://github.com/Blueforcer/awtrix3) a jeho přispěvatelům.

## Co je jinak

- **Česká písmena:** Á Č Ď É Ě Í Ň Ó Ř Š Ť Ú Ů Ý Ž (velká i malá; písmo hodin je jen velkými písmeny). Písmeno zůstává v plné výšce 5 bodů a znaménko je v řádku nad ním:
  - čárka `..#`, háček `.#.`, kroužek `#.#`.
- Nová písmena zabírají místa po málo používaných znacích latin-1: Ç → Č, Ð → Ď, Ë → Ě, Ñ → Ň, Ò → Ř, Å → Š, Õ → Ť, Ù → Ů, Î → Ž. Tyto původní znaky proto hodiny už nezobrazí.
- **Aktualizace** (`/api/doupdate`, MQTT `<prefix>/doupdate`) stahují `version` a `firmware/ulanzi/firmware.bin` z tohoto repozitáře místo z upstreamu.
- Verze se hlásí jako `0.98-cz1`.
- **FastLED je zafixovaný na 3.6.0.** AWTRIX 0.98 chce `^3.6.0` a PlatformIO dnes stáhne 3.10, se kterou program hned po startu spadne (Guru Meditation: Cache disabled but cached memory region accessed).

Celá změna je v [patches/awtrix-0.98-czech.patch](patches/awtrix-0.98-czech.patch). Písmo se generuje skriptem [tools/czech_font.py](tools/czech_font.py).

## Sestavení

```bash
git clone https://github.com/Blueforcer/awtrix3.git src
cd src && git checkout 0.98 && git apply ../patches/awtrix-0.98-czech.patch
pio run -e ulanzi
```

## Nahrání do hodin

- Poprvé přes místní síť: `curl -F "firmware=@firmware/ulanzi/firmware.bin" http://<IP hodin>/update`, nebo přes USB `esptool write-flash 0x10000 firmware.bin`.
- Další verze: nahrát nový `firmware/ulanzi/firmware.bin`, změnit `version` a spustit aktualizaci v hodinách (`/api/doupdate` nebo MQTT `doupdate`).

## Licence

Stejně jako AWTRIX 3: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (viz [LICENSE.md](LICENSE.md)). Jde o upravenou verzi, upstream ji nijak nepodporuje.
