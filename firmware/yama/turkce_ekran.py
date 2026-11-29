# mFk Games - MFK-DIY
# PlatformIO "pre" betigi: OLED ekrani Turkce yapar.
#
#  1) Turkce fontu (Ğ ğ İ ı Ş ş + Latin-1'deki Ç ç Ö ö Ü ü) src/graphics/fonts/ altina koyar.
#     Font yama/turkce_font/ klasorunden kopyalanir; yoksa turkce_font_uret.py ile uretilir.
#  2) OLED_TR secenegini ekler: ScreenFonts.h (font secimi), Screen.h (UTF-8 -> font kodu),
#     UIRenderer.cpp (Turkce harfler "cizilemez" sanilmasin).
#  3) Ekranda gorunen Ingilizce yazilari CEVIRILER tablosuna gore Turkceye cevirir.
#
# Tekrar calistirmak guvenlidir: uygulanmis degisiklikler atlanir. Meshtastic guncellenince
# bulunamayan bir satir olursa derleme durmaz, sadece "[mFk] UYARI" yazar; tabloyu duzeltmek yeter.
# Bu yamanin etkin olmasi icin env'de -D OLED_TR tanimli olmalidir.

import os
import re
import shutil

try:
    Import("env")  # noqa: F821  (PlatformIO tarafindan saglanir)
    KAYNAK = env.subst("$PROJECT_DIR")  # noqa: F821
except NameError:  # elle calistirma: python turkce_ekran.py
    env = None
    KAYNAK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kaynak")

YAMA = os.path.dirname(os.path.abspath(__file__)) if env is None else os.path.join(KAYNAK, "..", "yama")
SRC = os.path.join(KAYNAK, "src")
UYARILAR = []


def oku(yol):
    with open(os.path.join(SRC, yol), encoding="utf-8") as f:
        return f.read()


def yaz(yol, metin):
    with open(os.path.join(SRC, yol), "w", encoding="utf-8", newline="") as f:
        f.write(metin)


def uyar(mesaj):
    UYARILAR.append(mesaj)
    print("[mFk] UYARI: " + mesaj)


# ---------------------------------------------------------------- 1) font dosyalari
def font_kopyala():
    klasor = os.path.join(YAMA, "turkce_font")
    if not os.path.exists(os.path.join(klasor, "OLEDDisplayFontsTR.cpp")):
        import importlib.util
        spec = importlib.util.spec_from_file_location("turkce_font_uret", os.path.join(YAMA, "turkce_font_uret.py"))
        uretici = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(uretici)
        kaynak_font = None
        for kok, _d, dosyalar in os.walk(env.subst("$PROJECT_LIBDEPS_DIR") if env else KAYNAK):  # noqa: F821
            if "OLEDDisplayFonts.cpp" in dosyalar and "OLEDDisplayFonts.h" in dosyalar:
                kaynak_font = os.path.join(kok, "OLEDDisplayFonts.cpp")
                break
        if not kaynak_font:
            raise SystemExit("[mFk] HATA: OLEDDisplayFonts.cpp bulunamadi, Turkce font uretilemedi")
        uretici.uret(kaynak_font)
    for ad in ("OLEDDisplayFontsTR.h", "OLEDDisplayFontsTR.cpp"):
        shutil.copyfile(os.path.join(klasor, ad), os.path.join(SRC, "graphics", "fonts", ad))


# ---------------------------------------------------------------- 2) OLED_TR secenegi
TR_LOOKUP = """#if defined(OLED_TR)
        // mFk Games: Turkce harfler -> Windows-1254 font kodlari (yama/turkce_ekran.py)
        switch (last) {
        case 0xC4: {
            SKIPREST = false;
            if (ch == 0x9E)
                return (uint8_t)(0xD0); // Ğ
            if (ch == 0x9F)
                return (uint8_t)(0xF0); // ğ
            if (ch == 0xB0)
                return (uint8_t)(0xDD); // İ
            if (ch == 0xB1)
                return (uint8_t)(0xFD); // ı
            break;
        }
        case 0xC5: {
            SKIPREST = false;
            if (ch == 0x9E)
                return (uint8_t)(0xDE); // Ş
            if (ch == 0x9F)
                return (uint8_t)(0xFE); // ş
            break;
        }
        }

        if (ch == 0xC4 || ch == 0xC5)
            return (uint8_t)0;

#endif

"""

FONT_SEC = """// mFk Games: Turkce font (yama/turkce_ekran.py)
#ifdef OLED_TR
#define FONT_SMALL_LOCAL ArialMT_Plain_10_TR  // Height: 13
#define FONT_MEDIUM_LOCAL ArialMT_Plain_16_TR // Height: 19
#define FONT_LARGE_LOCAL ArialMT_Plain_24_TR  // Height: 28
#else
"""


def oled_tr_ekle():
    # ScreenFonts.h
    yol = os.path.join("graphics", "ScreenFonts.h")
    m = oku(yol)
    if "ArialMT_Plain_10_TR" not in m:
        m = m.replace("#pragma once\n", '#pragma once\n\n#ifdef OLED_TR\n#include "graphics/fonts/OLEDDisplayFontsTR.h"\n#endif\n', 1)
        bas = "#ifdef OLED_GR\n#define FONT_SMALL_LOCAL"
        son = "\n#if (defined(USE_EINK)"
        if bas not in m or son not in m:
            raise SystemExit("[mFk] HATA: ScreenFonts.h yapisi degismis, Turkce font eklenemedi")
        m = m.replace(bas, FONT_SEC + bas, 1)
        m = m.replace(son, "\n#endif // OLED_TR\n" + son, 1)
        yaz(yol, m)

    # Screen.h - UTF-8 cevirici
    yol = os.path.join("graphics", "Screen.h")
    m = oku(yol)
    if "defined(OLED_TR)" not in m:
        isaret = "        // If we already returned an unconvertable-character symbol"
        if isaret not in m:
            raise SystemExit("[mFk] HATA: Screen.h customFontTableLookup degismis, Turkce harf eslemesi eklenemedi")
        m = m.replace(isaret, TR_LOOKUP + isaret, 1)
        yaz(yol, m)

    # UIRenderer.cpp - haveGlyphs
    yol = os.path.join("graphics", "draw", "UIRenderer.cpp")
    m = oku(yol)
    eski = "#if defined(OLED_PL) || defined(OLED_UA) || defined(OLED_RU) || defined(OLED_CS)\n"
    if "defined(OLED_CS) || defined(OLED_TR)" not in m:
        if eski not in m:
            uyar("UIRenderer.cpp haveGlyphs satiri bulunamadi")
        else:
            yaz(yol, m.replace(eski, eski[:-1] + " || defined(OLED_TR)\n", 1))


# ---------------------------------------------------------------- 3) ceviriler
# (dosya, eski, yeni)  -> dosyadaki TUM eslesmeler degisir (strcmp ile karsilastirilanlar tutarli kalsin diye)
# ("re", dosya, desen, yeni, kontrol) -> duzenli ifade; "kontrol" metni dosyada varsa zaten uygulanmis sayilir
UI = "graphics/draw/UIRenderer.cpp"
DBG = "graphics/draw/DebugRenderer.cpp"
NL = "graphics/draw/NodeListRenderer.cpp"
MSG = "graphics/draw/MessageRenderer.cpp"
NOT = "graphics/draw/NotificationRenderer.cpp"
SCR = "graphics/Screen.cpp"
YENIDEN = '"Yeniden başlıyor..."'

CEVIRILER = [
    # --- Ana sayfa / cihaz / GPS (UIRenderer)
    (UI, '"Home"', '"Ana Sayfa"'),
    (UI, '"Position"', '"Konum"'),
    (UI, '"Fixed"', '"Sabit"'),
    (UI, '"Fixed GPS"', '"Sabit GPS"'),
    (UI, '"No Lock"', '"Kilit yok"'),
    (UI, '"No Sats"', '"Uydu yok"'),
    (UI, '"%u sats"', '"%u uydu"'),
    (UI, '"No GPS"', '"GPS yok"'),
    (UI, '"GPS off"', '"GPS kapalı"'),
    (UI, '"GPS not present"', '"GPS takılı değil"'),
    (UI, '"GPS is disabled"', '"GPS kapatıldı"'),
    (UI, '"No GPS present"', '"GPS takılı değil"'),
    (UI, '"No GPS Lock"', '"GPS kilidi yok"'),
    (UI, '"Out of Boundary"', '"Sınır dışı"'),
    (UI, '"Altitude: ', '"Yükseklik: '),
    (UI, '"Alt: ', '"Rakım: '),
    (UI, '"Lat: ', '"Enl: '),
    (UI, '"Lon: ', '"Boy: '),
    (UI, '"Last: ', '"Son: '),
    (UI, '"Up: "', '"Açık: "'),
    (UI, '"%sUp:"', '"%sAçık:"'),
    (UI, '"online"', '"aktif"'),
    (UI, '"Node";', '"Cihaz";'),
    (UI, '"Good"', '"İyi"'),
    (UI, '"Fair"', '"Orta"'),
    (UI, '"Bad"', '"Zayıf"'),
    (UI, '"%sSig:%s"', '"%sSinyal:%s"'),
    (UI, '" Heard:?"', '" Son:?"'),
    (UI, '"%sHeard:%d%c ago"', '"%sSon:%d%c önce"'),
    ("re", UI, r"\(days(\s*)\?\s*'d'(\s*):\s*hours\s*\?\s*'h'(\s*):\s*'m'\)", r"(days ? 'g' : hours ? 's' : 'd')", "(days ? 'g'"),
    (UI, '"%sDistance:', '"%sMesafe:'),
    (UI, '"%sBat:', '"%sPil:'),
    (UI, '"%sPlugged In', '"%sŞarjda'),
    ("re", UI, r'statusLine1 = "No";(\s*)statusLine2 = "Heading";', r'statusLine1 = "Yön";\1statusLine2 = "yok";', 'statusLine1 = "Yön";'),
    ("re", UI, r'statusLine1 = "No";(\s*)statusLine2 = "Fix";', r'statusLine1 = "Konum";\1statusLine2 = "yok";', 'statusLine1 = "Konum";'),
    (UI, '"ChUtil:"', '"Kanal:"'),
    (UI, '"BT off"', '"BT kapalı"'),
    (UI, '"Sleeping"', '"Uykuda"'),
    (UI, '"Screen Paused"', '"Ekran durdu"'),
    # --- LoRa / Sistem ekranlari (DebugRenderer)
    (DBG, '"LoRa Info"', '"LoRa Bilgi"'),
    (DBG, '"Role: %s"', '"Rol: %s"'),
    (DBG, '"Freq: ', '"Frek: '),
    (DBG, '"ChUtil:"', '"Kanal:"'),
    (DBG, '"ChUtil %2.0f%%"', '"Kanal %2.0f%%"'),
    (DBG, '"System"', '"Sistem"'),
    (DBG, '"Heap:"', '"Bellek:"'),
    (DBG, '"Ver: ', '"Sürüm: '),
    (DBG, '"Up: "', '"Açık: "'),
    (DBG, '"Client"', '"İstemci"'),
    (DBG, '"App"', '"Uygulama"'),
    (DBG, '"No %ss Connected"', '"%s bağlı değil"'),
    (DBG, ' Connected (', ' bağlı ('),
    # --- Cihaz listeleri (NodeListRenderer)
    (NL, '"Last Heard"', '"Son Duyulan"'),
    (NL, '"Hops/Signal"', '"Atlama/Sinyal"'),
    (NL, '"Hops/Sig"', '"Atlama/Sin"'),
    (NL, '"Nodes"', '"Cihazlar"'),
    (NL, '"Distance"', '"Mesafe"'),
    (NL, '"Bearings"', '"Yönler"'),
    # --- Mesajlar (MessageRenderer)
    (MSG, '"Messages"', '"Mesajlar"'),
    (MSG, '"No messages"', '"Mesaj yok"'),
    (MSG, '"Ch%d", currentChannel', '"Kanal %d", currentChannel'),
    (MSG, '"%s to %s"', '"%s önce > %s"'),
    (MSG, '"%us", seconds', '"%usn", seconds'),
    (MSG, '"%um", seconds', '"%udk", seconds'),
    (MSG, '"%uh", seconds', '"%usa", seconds'),
    (MSG, '"%ud", seconds', '"%ug", seconds'),
    (MSG, '"in #%s"', '"Kanal: #%s"'),
    (MSG, '"in Ch%d"', '"Kanal: %d"'),
    # --- Bildirimler ("Alert Received" NotificationRenderer'da strstr ile aranir: uc dosyada ayni olmali)
    (MSG, '"Alert Received from\\n%s"', '"Uyarı geldi:\\n%s"'),
    (SCR, '"Alert Received from\\n%s"', '"Uyarı geldi:\\n%s"'),
    (MSG, '"Alert Received"', '"Uyarı geldi"'),
    (SCR, '"Alert Received"', '"Uyarı geldi"'),
    (NOT, '"Alert Received"', '"Uyarı geldi"'),
    (MSG, '"New Message from\\n%s"', '"Yeni mesaj:\\n%s"'),
    (SCR, '"New Message from\\n%s"', '"Yeni mesaj:\\n%s"'),
    (MSG, '"New Message"', '"Yeni mesaj"'),
    (SCR, '"New Message"', '"Yeni mesaj"'),
    (SCR, '"Message", sizeof', '"Mesaj", sizeof'),
    (SCR, '"Resuming..."', '"Devam ediyor..."'),
    (NOT, '"Critical fault #%d"', '"Kritik hata #%d"'),
    (NOT, '"For help, please visit \\nmeshtastic.org"', '"Yardım için: \\nmeshtastic.org"'),
    (NOT, '"Updating"', '"Güncelleniyor"'),
    (NOT, '"Please be patient and do not power off."', '"Lütfen bekleyin, gücü kesmeyin."'),
    (NOT, '"Please wait . . ."', '"Lütfen bekleyin . . ."'),
    (NOT, '"Please wait . .  "', '"Lütfen bekleyin . .  "'),
    # --- Bluetooth eslestirme ekrani
    ("platform/nrf52/NRF52Bluetooth.cpp", '"Enter this code"', '"Bu kodu girin"'),
    ("platform/nrf52/NRF52Bluetooth.cpp", '"Name: "', '"Ad: "'),
    # --- Kisa bildirimler (banner)
    (SCR, '"Rebooting..."', YENIDEN),
    ("main.cpp", '"Rebooting..."', YENIDEN),
    ("mesh/RadioInterface.cpp", '"Rebooting..."', YENIDEN),
    ("modules/AdminModule.cpp", '"Rebooting..."', YENIDEN),
    ("modules/AdminModule.cpp", '"Device is rebooting\\ninto DFU mode."', '"Cihaz DFU moduna\\ngeçiyor."'),
    ("modules/SystemCommandsModule.cpp", '"Rebooting..."', YENIDEN),
    ("modules/SystemCommandsModule.cpp", '"Bluetooth OFF\\nRebooting"', '"Bluetooth KAPALI\\nYeniden başlıyor"'),
    ("modules/SystemCommandsModule.cpp", '"Bluetooth ON\\nRebooting"', '"Bluetooth AÇIK\\nYeniden başlıyor"'),
    ("modules/SystemCommandsModule.cpp", '"Bluetooth OFF"', '"Bluetooth KAPALI"'),
    ("modules/SystemCommandsModule.cpp", '"Position\\nSent"', '"Konum\\ngönderildi"'),
    ("modules/SystemCommandsModule.cpp", '"Node Info\\nSent"', '"Cihaz bilgisi\\ngönderildi"'),
    ("graphics/draw/MenuHandler.cpp", '"Rebooting..."', YENIDEN),
    ("graphics/draw/MenuHandler.cpp", '"Position\\nSent"', '"Konum\\ngönderildi"'),
    ("graphics/draw/MenuHandler.cpp", '"Node Info\\nSent"', '"Cihaz bilgisi\\ngönderildi"'),
    ("Power.cpp", '"Device is powered off.\\nConnect USB to start!"', '"Cihaz kapalı.\\nAçmak için USB tak!"'),
    ("Power.cpp", '"Shutting Down..."', '"Kapanıyor..."'),
]


def cevir():
    dosyalar = {}
    sayac = 0
    for satir in CEVIRILER:
        if satir[0] == "re":
            _, yol, desen, yeni, kontrol = satir
        else:
            yol, eski, yeni = satir
            desen = None
        if yol not in dosyalar:
            dosyalar[yol] = oku(yol)
        m = dosyalar[yol]
        if desen:
            m2, n = re.subn(desen, yeni, m)
            if n == 0 and kontrol not in m:
                uyar("%s: desen bulunamadi: %s" % (yol, desen))
        else:
            n = m.count(eski)
            if n == 0:
                if yeni not in m:
                    uyar("%s: bulunamadi: %s" % (yol, eski))
                continue
            m2 = m.replace(eski, yeni)
        sayac += n
        dosyalar[yol] = m2
    for yol, metin in dosyalar.items():
        if metin != oku(yol):
            yaz(yol, metin)
    return sayac


def turkce_ekran():
    font_kopyala()
    oled_tr_ekle()
    n = cevir()
    print("[mFk] Turkce ekran yamasi: %d yeni ceviri, %d uyari" % (n, len(UYARILAR)))


turkce_ekran()
