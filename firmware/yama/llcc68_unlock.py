# mFk Games - MFK-DIY
# PlatformIO "pre" betiği: RadioLib'in LLCC68 icin koydugu SF (spreading factor) sinirini kaldirir.
#
# Neden: LLCC68, SX1262 ile ayni silikon ailesidir; RadioLib ise datasheet'e uyup
# 250 kHz bant genisliginde SF>10'u reddeder. Bu yuzden Meshtastic'in varsayilan
# LongFast modu (SF11 / 250 kHz) LLCC68'de acilmaz. Bu betik, LLCC68::setSpreadingFactor
# fonksiyonunu dogrudan SX1262::setSpreadingFactor'a yonlendirir.
#
# Uyari: Bu, LLCC68'i datasheet disi bir ayarda calistirir. Calismasi beklenir ama
# Semtech tarafindan garanti edilmez.

import os
import re

Import("env")  # noqa: F821  (PlatformIO tarafindan saglanir)

MARKER = "// mFk Games: LLCC68 SF limit removed"


def patch_llcc68(*_args, **_kwargs):
    libdeps = os.path.join(env.subst("$PROJECT_LIBDEPS_DIR"), env.subst("$PIOENV"))  # noqa: F821
    target = None
    for root, _dirs, files in os.walk(libdeps):
        if "LLCC68.cpp" in files and root.replace("\\", "/").endswith("modules/LLCC68"):
            target = os.path.join(root, "LLCC68.cpp")
            break
    if not target:
        print("[mFk] UYARI: LLCC68.cpp bulunamadi, yama uygulanmadi")
        return

    with open(target, encoding="utf-8") as f:
        src = f.read()
    if MARKER in src:
        print("[mFk] LLCC68 yamasi zaten uygulanmis")
        return

    pattern = re.compile(r"(int16_t LLCC68::setSpreadingFactor\(uint8_t sf\)\s*\{).*?(\n\})", re.S)
    new_body = r"\1\n  " + MARKER + "\n  return(SX1262::setSpreadingFactor(sf));" + r"\2"
    patched, count = pattern.subn(new_body, src, count=1)
    if count != 1:
        raise SystemExit("[mFk] HATA: LLCC68::setSpreadingFactor bulunamadi, RadioLib surumu degismis olabilir")

    with open(target, "w", encoding="utf-8") as f:
        f.write(patched)
    print("[mFk] LLCC68 SF siniri kaldirildi: " + target)


patch_llcc68()
