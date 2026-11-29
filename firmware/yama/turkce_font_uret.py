# mFk Games - MFK-DIY
# Turkce OLED fontu ureticisi.
#
# ThingPulse kutuphanesindeki ArialMT_Plain_10/16/24 fontlarini (Latin-1, 0x20-0xFF) alir,
# Windows-1254 (Turkce kod sayfasi) ile ayni yerlere su harfleri cizer:
#   0xD0 = Ğ   0xF0 = ğ   0xDD = İ   0xFD = ı   0xDE = Ş   0xFE = ş
# Ç ç Ö ö Ü ü zaten Latin-1'de var. Cikti: turkce_font/OLEDDisplayFontsTR.{h,cpp}
#
# Kullanim:  python turkce_font_uret.py <OLEDDisplayFonts.cpp yolu> [--goster]
# (Normalde turkce_ekran.py derleme sirasinda bunu kendisi cagirir.)

import os
import re
import sys

BURASI = os.path.dirname(os.path.abspath(__file__))
CIKTI = os.path.join(BURASI, "turkce_font")
FONTLAR = ["ArialMT_Plain_10", "ArialMT_Plain_16", "ArialMT_Plain_24"]


def font_oku(metin, ad):
    m = re.search(r"const uint8_t " + ad + r"\[\] PROGMEM = \{(.*?)\};", metin, re.S)
    if not m:
        raise SystemExit("[mFk] HATA: font bulunamadi: " + ad)
    govde = re.sub(r"//[^\n]*", "", m.group(1))
    return [int(x, 16) for x in re.findall(r"0x[0-9A-Fa-f]{1,2}", govde)]


def coz(veri):
    """Fontu {kod: (genislik, set((x, y)))} sozlugune cevirir."""
    yuk, ilk, adet = veri[1], veri[2], veri[3]
    rh = 1 + (yuk - 1) // 8
    tablo_son = 4 + adet * 4
    glifler = {}
    for i in range(adet):
        msb, lsb, boy, gen = veri[4 + i * 4: 8 + i * 4]
        pik = set()
        if not (msb == 0xFF and lsb == 0xFF):
            ofs = tablo_son + ((msb << 8) | lsb)
            for b in range(boy):
                bayt = veri[ofs + b]
                x, satir = divmod(b, rh)
                for bit in range(8):
                    if bayt & (1 << bit):
                        pik.add((x, satir * 8 + bit))
        glifler[ilk + i] = (gen, pik)
    return glifler


def kodla(veri, glifler):
    yuk, ilk, adet = veri[1], veri[2], veri[3]
    rh = 1 + (yuk - 1) // 8
    tablo, govde = [], []
    for kod in range(ilk, ilk + adet):
        gen, pik = glifler[kod]
        if not pik:
            tablo += [0xFF, 0xFF, 0x00, gen]
            continue
        sutun = max(x for x, _ in pik) + 1
        baytlar = [0] * (sutun * rh)
        for x, y in pik:
            baytlar[x * rh + y // 8] |= 1 << (y % 8)
        while baytlar and baytlar[-1] == 0:
            baytlar.pop()
        ofs = len(govde)
        tablo += [(ofs >> 8) & 0xFF, ofs & 0xFF, len(baytlar), gen]
        govde += baytlar
    return veri[:4] + tablo + govde


def satirlar(pik):
    return sorted({y for _, y in pik})


def ust_parca(pik):
    """Glifin en ustteki, bos satirla ayrilmis parcasini (nokta / aksan) dondurur."""
    ys = satirlar(pik)
    parca = []
    for i, y in enumerate(ys):
        if i and y != ys[i - 1] + 1:
            break
        parca.append(y)
    return {(x, y) for x, y in pik if y in parca}


def merkez(pik):
    xs = [x for x, _ in pik]
    return (min(xs) + max(xs)) / 2.0


def kaydir(pik, dx, dy=0):
    return {(x + dx, y + dy) for x, y in pik}


def turkce_ekle(g):
    yeni = dict(g)
    C, c = g[ord("C")][1], g[ord("c")][1]
    Cc, cc = g[0xC7][1], g[0xE7][1]           # Ç ç
    O, o = g[ord("O")][1], g[ord("o")][1]
    Ou, ou = g[0xD6][1], g[0xF6][1]           # Ö ö
    i_k = g[ord("i")][1]

    # Cedilla (Ç - C), S ve s'ye tasinir
    ced_b, ced_k = Cc - C, cc - c
    for hedef, kaynak, ced, ref in ((0xDE, "S", ced_b, C), (0xFE, "s", ced_k, c)):
        gen, pik = g[ord(kaynak)]
        dx = round(merkez(pik) - merkez(ref))
        yeni[hedef] = (gen, pik | kaydir(ced, dx))

    # ı : i'nin noktasi silinir
    nokta_i = ust_parca(i_k)
    yeni[0xFD] = (g[ord("i")][0], i_k - nokta_i)

    # İ : I'nin ustune, Ö'nun iki noktasindan biri ortalanir
    umlaut_b = Ou - O
    xs = sorted({x for x, _ in umlaut_b})
    sol = [xs[0]]
    for x in xs[1:]:
        if x != sol[-1] + 1:
            break
        sol.append(x)
    tek_nokta = {(x, y) for x, y in umlaut_b if x in sol}
    gen, I = g[ord("I")]
    yeni[0xDD] = (gen, I | kaydir(tek_nokta, round(merkez(I) - merkez(tek_nokta))))

    # Ğ ğ : breve (yay) - umlaut'un kapladigi alana U seklinde cizilir
    def breve(umlaut, govde):
        ys = satirlar(umlaut)
        xs = sorted({x for x, _ in umlaut})
        genis = max(3, xs[-1] - xs[0] + 1)
        alt = ys[-1]
        yuksek = max(2, len(ys))
        ust = alt - yuksek + 1
        x0 = round(merkez(govde) - (genis - 1) / 2.0)
        pik = {(x0 + k, alt) for k in range(1, genis - 1)}
        for y in range(ust, alt + 1):
            pik |= {(x0, y), (x0 + genis - 1, y)}
        return {(x, y) for x, y in pik if y >= 0}

    gen, G = g[ord("G")]
    yeni[0xD0] = (gen, G | breve(umlaut_b, G))
    gen, gk = g[ord("g")]
    yeni[0xF0] = (gen, gk | breve(ou - o, gk))
    return yeni


def goster(glifler, yuk):
    for kod in (0xD0, 0xF0, 0xDD, 0xFD, 0xDE, 0xFE, 0xC7, 0xE7, 0xD6, 0xF6, 0xDC, 0xFC):
        gen, pik = glifler[kod]
        print("--- %s (0x%02X)" % (bytes([kod]).decode("cp1254"), kod))
        w = max([gen] + [x + 1 for x, _ in pik])
        for y in range(yuk):
            print("".join("#" if (x, y) in pik else "." for x in range(w)))


def c_dizi(ad, veri):
    adet = veri[3]
    out = ["const uint8_t %s_TR[] PROGMEM = {" % ad]
    out.append("    0x%02X, // Width: %d" % (veri[0], veri[0]))
    out.append("    0x%02X, // Height: %d" % (veri[1], veri[1]))
    out.append("    0x%02X, // First char: %d" % (veri[2], veri[2]))
    out.append("    0x%02X, // Number of chars: %d" % (veri[3], veri[3]))
    out.append("    // Jump Table:")
    for i in range(adet):
        out.append("    " + ", ".join("0x%02X" % b for b in veri[4 + i * 4: 8 + i * 4]) + ", // %d" % (veri[2] + i))
    out.append("    // Font Data:")
    govde = veri[4 + adet * 4:]
    for k in range(0, len(govde), 16):
        out.append("    " + ", ".join("0x%02X" % b for b in govde[k:k + 16]) + ",")
    out.append("};")
    return "\n".join(out)


def uret(kaynak_h, goster_mi=False):
    metin = open(kaynak_h, encoding="utf-8", errors="replace").read()
    os.makedirs(CIKTI, exist_ok=True)
    diziler = []
    for ad in FONTLAR:
        veri = font_oku(metin, ad)
        if veri[2] != 0x20 or veri[2] + veri[3] - 1 < 0xFE:
            raise SystemExit("[mFk] HATA: %s Latin-1 araligini kapsamiyor" % ad)
        g = turkce_ekle(coz(veri))
        if goster_mi:
            print("=========", ad)
            goster(g, veri[1])
        diziler.append(c_dizi(ad, kodla(veri, g)))

    h = ("// mFk Games - otomatik uretildi (yama/turkce_font_uret.py), elle degistirme\n"
         "#ifndef OLEDDISPLAYFONTSTR_h\n#define OLEDDISPLAYFONTSTR_h\n\n"
         "#ifdef ARDUINO\n#include <Arduino.h>\n#elif __MBED__\n#define PROGMEM\n#endif\n"
         + "".join("extern const uint8_t %s_TR[] PROGMEM;\n" % ad for ad in FONTLAR)
         + "#endif\n")
    cpp = ("// trunk-ignore-all(clang-format): Preserve long lines\n"
           "// mFk Games - otomatik uretildi (yama/turkce_font_uret.py), elle degistirme\n"
           "// Windows-1254 yerlesimi: D0=Ğ F0=ğ DD=İ FD=ı DE=Ş FE=ş\n"
           "#ifdef OLED_TR\n#include \"OLEDDisplayFontsTR.h\"\n\n"
           + "\n\n".join(diziler) + "\n#endif // OLED_TR\n")
    with open(os.path.join(CIKTI, "OLEDDisplayFontsTR.h"), "w", encoding="utf-8", newline="\n") as f:
        f.write(h)
    with open(os.path.join(CIKTI, "OLEDDisplayFontsTR.cpp"), "w", encoding="utf-8", newline="\n") as f:
        f.write(cpp)
    return CIKTI


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__ or "kullanim: python turkce_font_uret.py <OLEDDisplayFonts.cpp> [--goster]")
    print("[mFk] Turkce font yazildi: " + uret(sys.argv[1], "--goster" in sys.argv))
