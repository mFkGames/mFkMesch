"""Mukavva kutu şablonu (A4, 1:1; çizim birimi mm, etiketler cm). Çıktı: ../kutu_sablonu.svg/.png/.pdf
Kullanım: python kutu_sablonu.py
"""
import os, pathlib, subprocess, tempfile

T = 2.0                 # mukavva kalınlığı
IW, IH, ID = 38, 82, 20 # iç en, boy, derinlik (boy: ilk sürümün 52'si montajda 3 cm kısa kaldı)
OW, OH, OD = IW + 2*T, IH + 2*T, ID + 2*T

CUT, HOLE, PART, NOTE = "#000", "#d00000", "#1d4ed8", "#444"
o = []
def r(x, y, w, h, stroke=CUT, sw=0.35, fill="none", dash=None, rx=0):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def t(x, y, s, size=2.6, anchor="start", color="#000", bold=False, rot=0):
    b = ' font-weight="bold"' if bold else ""
    tr = f' transform="rotate({rot} {x:.2f} {y:.2f})"' if rot else ""
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" text-anchor="{anchor}" fill="{color}"{b}{tr}>{s}</text>')
def l(x1, y1, x2, y2, stroke=NOTE, sw=0.25, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def cm(v):   # mm -> "4,2" (cm, Türkçe virgül)
    return f"{v/10:g}".replace(".", ",")
def dim_h(x, y, w, s):   # yatay ölçü çizgisi
    l(x, y, x + w, y, sw=0.2); l(x, y-1, x, y+1, sw=0.2); l(x+w, y-1, x+w, y+1, sw=0.2)
    t(x + w/2, y - 0.8, s, 2.2, "middle", NOTE)
def dim_v(x, y, h, s):
    l(x, y, x, y + h, sw=0.2); l(x-1, y, x+1, y, sw=0.2); l(x-1, y+h, x+1, y+h, sw=0.2)
    t(x - 0.8, y + h/2, s, 2.2, "middle", NOTE, rot=-90)

# ---------------- başlık ----------------
t(105, 12, "mFkMesch · Mukavva Kutu Şablonu", 5.5, "middle", bold=True)
t(105, 18, f"Mukavva {cm(T)} cm · İç {cm(IW)}×{cm(IH)}×{cm(ID)} cm · Dış {cm(OW)}×{cm(OH)}×{cm(OD)} cm · Ekran ön yüzde · ölçüler cm", 3, "middle", NOTE)
t(105, 23, "%100 ölçekte (\"gerçek boyut\") yazdır, sonra en alttaki 10 cm cetvelini cetvelle kontrol et.", 2.6, "middle", HOLE)

# ---------------- 1:1 parçalar ----------------
t(12, 31, "1) KESİM PARÇALARI — GERÇEK BOYUT (1:1)", 3.4, bold=True)
y0 = 40
# Ön yüz (ekran üstte, USB-C altta)
x = 18
r(x, y0, OW, OH)
r(x + 9.5, y0 + 9, 23, 12, HOLE, 0.45)           # ekran penceresi
t(x + OW/2, y0 + 16, "PENCERE", 2.2, "middle", HOLE)
t(x + OW/2, y0 + 19, "2,3×1,2", 2.0, "middle", HOLE)
t(x + OW/2, y0 + OH/2 + 8, "ÖN YÜZ", 3, "middle", bold=True)
t(x + OW/2, y0 + OH/2 + 12, "(ekran)", 2.4, "middle", NOTE)
t(x + OW/2, y0 + 3.5, "↑ ÜST", 2.2, "middle", NOTE)
dim_h(x, y0 - 2.5, OW, cm(OW)); dim_v(x - 2.5, y0, OH, cm(OH))
dim_v(x + 7, y0, 9, "0,9")
# Arka kapak
x = 72
r(x, y0, OW, OH)
t(x + OW/2, y0 + OH/2 - 2, "ARKA KAPAK", 3, "middle", bold=True)
t(x + OW/2, y0 + OH/2 + 2.5, "(pil buradan çıkar,", 2.3, "middle", NOTE)
t(x + OW/2, y0 + OH/2 + 6, "bantla / sıkı geçme)", 2.3, "middle", NOTE)
dim_h(x, y0 - 2.5, OW, cm(OW))
# Sol duvar (anahtar)
x = 128
r(x, y0, ID, IH)
r(x + ID/2 - 1.25, y0 + 10 - 3, 2.5, 6, HOLE, 0.45)   # anahtar yarığı
t(x + ID/2, y0 + 3.2, "ön ←", 2.0, "middle", NOTE)
t(x + ID/2, y0 + 20, "anahtar", 2.0, "middle", HOLE)
t(x + ID/2, y0 + 22.5, "0,6×0,25", 2.0, "middle", HOLE)
t(x + ID/2, y0 + IH/2 + 4, "SOL", 3, "middle", bold=True)
t(x + ID/2, y0 + IH/2 + 8, "DUVAR", 2.6, "middle", bold=True)
dim_h(x, y0 - 2.5, ID, cm(ID)); dim_v(x + ID + 2.5, y0, IH, cm(IH))
# Sağ duvar (anten)
x = 160
r(x, y0, ID, IH)
r(x + 1, y0 + 3.5, 10, 45, PART, 0.3, "#dbeafe", "1.2 0.8")
t(x + 6, y0 + 26, "ANTEN (içe yapışır)", 2.0, "middle", PART, rot=-90)
t(x + 15.5, y0 + IH/2, "SAĞ DUVAR", 2.6, "middle", bold=True, rot=-90)
t(x + 1, y0 + IH - 1, "ön", 1.8, "start", NOTE)
dim_h(x, y0 - 2.5, ID, cm(ID))
# Üst / alt duvar
y1 = y0 + OH + 8
x = 18
r(x, y1, OW, ID)
t(x + OW/2, y1 + 11, "ÜST DUVAR", 3, "middle", bold=True)
t(x + 1, y1 + 3, "ön kenar", 1.8, "start", NOTE)
dim_h(x, y1 - 2.5, OW, cm(OW)); dim_v(x - 2.5, y1, ID, cm(ID))
x = 72
r(x, y1, OW, ID)
r(x + 12 - 5, y1 + 6, 10, 5, HOLE, 0.45)          # USB-C
t(x + 12, y1 + 15.5, "USB-C 1×0,5", 2.0, "middle", HOLE)
t(x + 31, y1 + 11, "ALT DUVAR", 2.8, "middle", bold=True)
t(x + 1, y1 + 3, "ön kenar", 1.8, "start", NOTE)
t(x + OW/2, y1 + ID + 3.5, "önden bakınca SOL ←→ SAĞ", 2.0, "middle", NOTE)
dim_h(x, y1 - 2.5, OW, cm(OW))

# açıklama
yl = y1 + ID + 11
r(12, yl - 3.2, 3, 3, CUT, 0.35); t(17, yl - 0.6, "siyah = dış kesim", 2.4)
r(52, yl - 3.2, 3, 3, HOLE, 0.45); t(57, yl - 0.6, "kırmızı = delik / pencere (önce bunları kes)", 2.4)
r(130, yl - 3.2, 3, 3, PART, 0.3, "#dbeafe", "1.2 0.8"); t(135, yl - 0.6, "mavi kesik = yapıştırma yeri", 2.4)
t(12, yl + 5, "Montaj: 4 duvarı ön yüzün ARKASINA, kenarlarına sıcak silikonla yapıştır. Üst/alt duvarlar yan duvarların uçlarını kapatır.", 2.3, color=NOTE)
t(12, yl + 9, "Delikleri kesmeden önce parçaları yerine tutup kalemle teyit et (modüller arası ±0,1 cm fark olabilir).", 2.3, color=NOTE)

# ---------------- iç yerleşim (0.8x) ----------------
S = 0.8
ys = yl + 18
t(12, ys, "2) İÇ YERLEŞİM — ÖNDEN (0,8×)", 3.4, bold=True)
yv = ys + 8
def panel(x, title, sub):
    r(x, yv, IW*S, IH*S, CUT, 0.5)
    t(x + IW*S/2, yv - 2, title, 2.4, "middle", bold=True)
    t(x + IW*S/2, yv + IH*S + 3.5, sub, 1.9, "middle", NOTE)
def part(x0, x, y, w, h, label, fill, lab2=None, size=1.8):
    r(x0 + x*S, yv + y*S, w*S, h*S, "#333", 0.3, fill, rx=0.6)
    cy = yv + (y + h/2)*S
    t(x0 + (x + w/2)*S, cy + (0 if lab2 else 0.7), label, size, "middle", bold=True)
    if lab2: t(x0 + (x + w/2)*S, cy + 2.6, lab2, 1.6, "middle", NOTE)

B = IH - 52   # alttaki (USB tarafı) parçaların ilk sürüme göre kayması
# Katman A: OLED (üstte) + kondansatör
xa = 14
panel(xa, "A · ön", "ön yüzün arkası")
part(xa, 5.25, 0, 27.5, 27.8, "OLED", "#fef3c7", "2,75×2,78")
r(xa + 7.5*S, yv + 7*S, 23*S, 12*S, HOLE, 0.35, None, "1 0.6")
part(xa, 12, 36 + B, 14, 8, "220µF", "#e5e7eb")
# Katman B: ProMicro (altta, USB-C) + Ra + anahtar
xb = 54
panel(xb, "B · orta", "USB-C alt deliğe")
part(xb, 1, 19 + B, 18, 33, "ProMicro", "#dcfce7", "1,8×3,3")
r(xb + 6*S, yv + (51 + B)*S, 8*S, 2.5*S, HOLE, 0.35, "#fee2e2")
part(xb, 21, 28 + B, 16, 17, "Ra-01", "#ede9fe", "1,6×1,7")
part(xb, 0, 6, 3.6, 8.6, "", "#e5e7eb")
t(xb + 5*S, yv + 10.5*S, "anahtar", 1.7, "start", NOTE)
o.append(f'<rect x="{xb + 37*S:.2f}" y="{yv + 3.5*S:.2f}" width="{1*S:.2f}" height="{45*S:.2f}" fill="{PART}"/>')
t(xb + 35*S, yv + 14*S, "anten", 1.7, "end", PART)
l(xb + 33*S, yv + (30 + B)*S, xb + 37*S, yv + 40*S, PART, 0.3)   # IPEX kablosu
# Katman C: pil
xc = 94
panel(xc, "C · arka", "arka kapağın önü")
part(xc, 4, (IH - 40)/2, 30, 40, "LiPo", "#fee2e2", "503040")

# ---------------- kesit ----------------
K, xk = 1.2, 134
yk = yv
t(130, ys, "3) ÜSTTEN KESİT (1,2×)", 3.4, bold=True)
r(xk, yk, OW*K, OD*K, CUT, 0.5)
layers = [(0, T, "#a3a3a3", "ön yüz"), (T, 6, "#fef3c7", "OLED ~0,6"), (T+6, 6, "#dcfce7", "ProMicro+Ra ~0,6"),
          (T+12, 6, "#fee2e2", "pil ~0,6"), (T+18, 2, "#f3f4f6", "sünger"), (T+20, T, "#a3a3a3", "arka kapak")]
for d, h, c, name in layers:
    r(xk + T*K if 0 < d < T+20 else xk, yk + d*K, (IW if 0 < d < T+20 else OW)*K, h*K, "#555", 0.2, c)
r(xk, yk + T*K, T*K, ID*K, "#555", 0.2, "#a3a3a3"); r(xk + (OW-T)*K, yk + T*K, T*K, ID*K, "#555", 0.2, "#a3a3a3")
o.append(f'<rect x="{xk + (OW-T)*K - 0.6:.2f}" y="{yk + (T+1)*K:.2f}" width="0.6" height="{10*K:.2f}" fill="{PART}"/>')
lab_y = [yk + 0.5, yk + 5.5, yk + 11.5, yk + 18, yk + 23.5, yk + 28.5]   # etiketler çakışmasın
for (d, h, c, name), ty in zip(layers, lab_y):
    t(xk + OW*K + 4, ty + 0.7, name, 1.9)
    l(xk + OW*K, yk + (d + h/2)*K, xk + OW*K + 3, ty, NOTE, 0.2)
dim_v(xk - 2.5, yk, OD, cm(OD))
t(xk + 1, yk - 0.8, "ÖN ↑", 1.8, color=NOTE)
# notlar
xn, yn = 130, yk + OD*K + 8
notes = ["• Anten pile değmesin; sağ duvarın ön yarısında.",
         "• İç boy 8,2 cm: 5 cm'lik pil (603450) de sığar.",
         "• OLED'in pinleri üstte; ekran pencereye ortalı.",
         "• Kutu metal değil; LoRa sinyali için uygun.",
         "• Ara katmanlara ince karton koy: kısa devre olmaz."]
for i, s in enumerate(notes):
    t(xn, yn + i*4.5, s, 2.1, color=NOTE)
# 10 cm kontrol cetveli (sayfa altında ortalı, kenarlara taşmaz)
x, y = 55, 276
o.append(f'<rect x="{x}" y="{y}" width="100" height="3" fill="#000"/>')
for i in range(0, 101):
    h = 2 if i % 10 == 0 else (1.4 if i % 5 == 0 else 0.8)
    l(x + i, y + 3, x + i, y + 3 + h, CUT, 0.2 if i % 10 else 0.25)
    if i % 10 == 0: t(x + i, y + 8, str(i // 10), 1.8, "middle")
t(x + 50, y - 1.5, "KONTROL: tam 10 cm olmalı", 2.4, "middle", bold=True)
print("alt kenar (mm):", round(yv + IH*S + 3.5, 1), "/ 297")

svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297" '
       'font-family="Arial, Helvetica, sans-serif">\n<rect width="210" height="297" fill="#fff"/>\n'
       + "\n".join(o) + "\n</svg>\n")

out = pathlib.Path(__file__).resolve().parent.parent / "kutu_sablonu.svg"
out.write_text(svg, encoding="utf-8")
print("SVG:", out)

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
tmp = pathlib.Path(tempfile.gettempdir())
# PDF (1:1 A4)
h1 = tmp / "mfk_kutu_pdf.html"
h1.write_text(f'<html><head><style>@page{{size:A4;margin:0}}html,body{{margin:0}}</style></head>'
              f'<body><img src="{out.as_uri()}" style="width:210mm;height:297mm;display:block"></body></html>', encoding="utf-8")
pdf = out.with_suffix(".pdf")
subprocess.run([EDGE, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", h1.as_uri()],
               check=True, capture_output=True)
print("PDF:", pdf)
# PNG (önizleme, 5 px/mm)
P = 5
h2 = tmp / "mfk_kutu_png.html"
h2.write_text(f'<html><body style="margin:0"><img src="{out.as_uri()}" style="width:{210*P}px;height:{297*P}px;display:block"></body></html>', encoding="utf-8")
png = out.with_suffix(".png")
subprocess.run([EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                f"--window-size={210*P},{297*P}", f"--screenshot={png}", h2.as_uri()], check=True, capture_output=True)
print("PNG:", png)
