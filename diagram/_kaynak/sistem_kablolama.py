
def cap_svg(x, y, w=90, h=46):
    """Yatay duran elektrolitik kondansatör gövdesi: mavi gövde, üstte beyaz (−) şerit."""
    return [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#2563eb" stroke="#bfdbfe" stroke-width="2"/>',
        f'<rect x="{x+4}" y="{y+3}" width="{w-8}" height="13" rx="5" fill="#e2e8f0"/>',
        f'<text x="{x+w/2}" y="{y+14}" fill="#1e3a8a" font-size="13" font-weight="bold" text-anchor="middle">− − − −</text>',
        f'<text x="{x+w/2}" y="{y+36}" fill="#ffffff" font-size="13" font-weight="bold" text-anchor="middle">220µF</text>',
    ]

def generate_svg():
    w = 2100
    h = 1400

    pm_x = 840
    pm_y = 170
    pm_w = 260
    pm_h = 760

    ol_x = 90
    ol_y = 170
    ol_w = 340
    ol_h = 370

    bat_x = 90
    bat_y = 660
    bat_w = 340
    bat_h = 200

    ra_x = 1480
    ra_y = 170
    ra_w = 520
    ra_h = 760

    sw_x = 840
    sw_y = 960
    sw_w = 260
    sw_h = 110

    # Colors
    C_LIPO_NEG   = "#000000"
    C_LIPO_POS   = "#b91c1c"
    C_SWITCH_BPL = "#ef4444"
    C_LORA_VCC   = "#f97316"
    C_OLED_VCC   = "#f43f5e"
    C_OLED_GND   = "#475569"
    C_LORA_GND   = "#94a3b8"
    C_OLED_SCL   = "#10b981"
    C_OLED_SDA   = "#84cc16"
    C_LORA_BUSY  = "#d946ef"
    C_LORA_MISO  = "#eab308"
    C_LORA_MOSI  = "#06b6d4"
    C_LORA_NSS   = "#2563eb"
    C_LORA_SCK   = "#6366f1"
    C_LORA_DIO1  = "#8b5cf6"
    C_LORA_RST   = "#f59e0b"
    C_LORA_RXEN  = "#f8fafc"
    C_BRIDGE     = "#ef4444"
    C_UNUSED     = "#475569"
    C_LORA_GND2  = "#64748b"

    svg = []
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#0f172a; font-family: Segoe UI, sans-serif;">')

    # Header
    svg.append('<rect x="0" y="0" width="2100" height="85" fill="#1e293b"/>')
    svg.append('<line x1="0" y1="85" x2="2100" y2="85" stroke="#f97316" stroke-width="3"/>')
    svg.append('<text x="40" y="42" fill="#ffffff" font-size="26" font-weight="bold">MFK-DIY · TÜM SİSTEM KABLOLAMA PLANI (Ra-01SCH ARKA YÜZÜNE GÖRE)</text>')
    svg.append('<text x="40" y="70" fill="#94a3b8" font-size="14">OLED, LiPo pil, aç/kapa anahtarı, ProMicro ve Ra-01SCH (arka yüz). Modülün arka baskısında “Ra-01S A518” yazar; bu normaldir, kart Ra-01SCH ile ortaktır.</text>')

    # 1. ProMicro
    svg.append(f'<rect x="{pm_x+5}" y="{pm_y+7}" width="{pm_w}" height="{pm_h}" rx="16" fill="#05080f"/>')
    svg.append(f'<rect x="{pm_x}" y="{pm_y}" width="{pm_w}" height="{pm_h}" rx="16" fill="#111827" stroke="#3b82f6" stroke-width="2"/>')
    svg.append(f'<rect x="{pm_x+pm_w//2-38}" y="{pm_y-18}" width="76" height="32" rx="6" fill="#94a3b8" stroke="#475569" stroke-width="2"/>')
    svg.append(f'<rect x="{pm_x+pm_w//2-28}" y="{pm_y-12}" width="56" height="20" rx="4" fill="#0f172a"/>')
    svg.append(f'<text x="{pm_x+pm_w//2}" y="{pm_y+3}" fill="#e2e8f0" font-size="13" font-weight="bold" text-anchor="middle">USB-C</text>')
    svg.append(f'<text x="{pm_x+pm_w//2}" y="{pm_y+52}" fill="#ffffff" font-size="17" font-weight="bold" text-anchor="middle">nRF52840 ProMicro</text>')
    svg.append(f'<text x="{pm_x+pm_w//2}" y="{pm_y+75}" fill="#94a3b8" font-size="12" text-anchor="middle">Ana İşlemci / BLE</text>')

    # MCU Chip
    svg.append(f'<rect x="{pm_x+65}" y="{pm_y+290}" width="{pm_w-130}" height="140" rx="6" fill="#1e293b" stroke="#334155" stroke-width="2"/>')
    svg.append(f'<text x="{pm_x+pm_w//2}" y="{pm_y+360}" fill="#f8fafc" font-size="17" font-weight="bold" text-anchor="middle">nRF52840</text>')
    svg.append(f'<text x="{pm_x+pm_w//2}" y="{pm_y+385}" fill="#94a3b8" font-size="12" text-anchor="middle">QIAA-R</text>')

    pm_left = [
        ("B-", C_LIPO_NEG), ("006", C_UNUSED), ("008", C_UNUSED), ("GND", C_LORA_GND),
        ("GND", C_OLED_GND), ("017", C_LORA_RXEN), ("020", C_UNUSED), ("022", C_UNUSED),
        ("024", C_UNUSED), ("100", C_UNUSED), ("011", C_OLED_SCL), ("104", C_OLED_SDA), ("106", C_UNUSED)
    ]
    pm_right = [
        ("B+", C_SWITCH_BPL), ("RAW", C_UNUSED), ("GND", C_LORA_GND2), ("RST", C_UNUSED),
        ("VCC", C_LORA_VCC), ("031", C_UNUSED), ("029", C_LORA_BUSY), ("002", C_LORA_MISO),
        ("115", C_LORA_MOSI), ("113", C_LORA_NSS), ("111", C_LORA_SCK), ("010", C_LORA_DIO1), ("009", C_LORA_RST)
    ]

    pm_left_coords = {}
    pm_right_coords = {}
    py_start = pm_y + 95
    py_step = (pm_h - 120) / 12

    for i, (name, col) in enumerate(pm_left):
        px = pm_x + 18
        py = py_start + i * py_step
        pm_left_coords[i+1] = (px, py)
        svg.append(f'<circle cx="{px}" cy="{py}" r="8" fill="#0f172a" stroke="#d97706" stroke-width="2"/>')
        svg.append(f'<circle cx="{px}" cy="{py}" r="4" fill="{col}"/>')
        svg.append(f'<text x="{px+15}" y="{py+5}" fill="#f8fafc" font-size="13" font-weight="bold">{name}</text>')

    for i, (name, col) in enumerate(pm_right):
        px = pm_x + pm_w - 18
        py = py_start + i * py_step
        pm_right_coords[i+1] = (px, py)
        svg.append(f'<circle cx="{px}" cy="{py}" r="8" fill="#0f172a" stroke="#d97706" stroke-width="2"/>')
        svg.append(f'<circle cx="{px}" cy="{py}" r="4" fill="{col}"/>')
        svg.append(f'<text x="{px-15}" y="{py+5}" fill="#f8fafc" font-size="13" font-weight="bold" text-anchor="end">{name}</text>')

    # 2. OLED
    svg.append(f'<rect x="{ol_x+5}" y="{ol_y+7}" width="{ol_w}" height="{ol_h}" rx="14" fill="#05080f"/>')
    svg.append(f'<rect x="{ol_x}" y="{ol_y}" width="{ol_w}" height="{ol_h}" rx="14" fill="#1e293b" stroke="#3b82f6" stroke-width="2"/>')
    svg.append(f'<text x="{ol_x+25}" y="{ol_y+36}" fill="#ffffff" font-size="17" font-weight="bold">0.96" I2C OLED Ekran</text>')
    svg.append(f'<text x="{ol_x+25}" y="{ol_y+58}" fill="#94a3b8" font-size="12">SSD1306 Modülü · 128x64</text>')
    svg.append(f'<rect x="{ol_x+20}" y="{ol_y+75}" width="{ol_w-40}" height="200" rx="6" fill="#0a0f1e" stroke="#334155" stroke-width="2"/>')
    svg.append(f'<text x="{ol_x+45}" y="{ol_y+125}" fill="#38bdf8" font-size="17" font-weight="bold">MESHTASTIC</text>')
    svg.append(f'<text x="{ol_x+45}" y="{ol_y+155}" fill="#ffffff" font-size="17" font-weight="bold">mFk DIY Node</text>')
    svg.append(f'<text x="{ol_x+45}" y="{ol_y+190}" fill="#4ade80" font-size="11">Bat: 4.18V (99%)</text>')
    svg.append(f'<text x="{ol_x+45}" y="{ol_y+220}" fill="#facc15" font-size="11">EU_868 · 869.525 MHz</text>')

    oled_pins = {}
    ol_configs = [("GND", C_OLED_GND), ("VCC", C_OLED_VCC), ("SCL", C_OLED_SCL), ("SDA", C_OLED_SDA)]
    ol_py = ol_y + ol_h - 65
    ol_px_start = ol_x + 45
    ol_px_step = (ol_w - 90) / 3

    for i, (name, col) in enumerate(ol_configs):
        px = ol_px_start + i * ol_px_step
        py = ol_py
        oled_pins[name] = (px, py)
        svg.append(f'<circle cx="{px}" cy="{py}" r="7" fill="#0f172a" stroke="#d97706" stroke-width="2"/>')
        svg.append(f'<circle cx="{px}" cy="{py}" r="4" fill="{col}"/>')
        svg.append(f'<text x="{px}" y="{py-14}" fill="#f8fafc" font-size="13" font-weight="bold" text-anchor="middle">{name}</text>')

    # 3. LiPo
    svg.append(f'<rect x="{bat_x+5}" y="{bat_y+7}" width="{bat_w}" height="{bat_h}" rx="14" fill="#05080f"/>')
    svg.append(f'<rect x="{bat_x}" y="{bat_y}" width="{bat_w}" height="{bat_h}" rx="14" fill="#e2e8f0" stroke="#94a3b8" stroke-width="2"/>')
    svg.append(f'<rect x="{bat_x+bat_w-35}" y="{bat_y}" width="35" height="{bat_h}" rx="4" fill="#d97706"/>')
    svg.append(f'<text x="{bat_x+25}" y="{bat_y+65}" fill="#0f172a" font-size="26" font-weight="bold">3.7V LiPo Batarya</text>')
    svg.append(f'<text x="{bat_x+25}" y="{bat_y+105}" fill="#334155" font-size="17" font-weight="bold">500–1000 mAh</text>')
    svg.append(f'<text x="{bat_x+25}" y="{bat_y+135}" fill="#64748b" font-size="14">Dahili Koruma Kartlı (BMS)</text>')

    bat_neg = (bat_x + bat_w - 8, bat_y + 65)
    bat_pos = (bat_x + bat_w - 8, bat_y + 135)
    svg.append(f'<circle cx="{bat_neg[0]}" cy="{bat_neg[1]}" r="7" fill="#0f172a"/>')
    svg.append(f'<text x="{bat_neg[0]-25}" y="{bat_neg[1]+8}" fill="#ffffff" font-size="24" font-weight="bold">−</text>')
    svg.append(f'<circle cx="{bat_pos[0]}" cy="{bat_pos[1]}" r="7" fill="{C_LIPO_POS}"/>')
    svg.append(f'<text x="{bat_pos[0]-25}" y="{bat_pos[1]+8}" fill="#ffffff" font-size="24" font-weight="bold">+</text>')

    # 4. Ra-01SCH arka yüz
    svg.append(f'<rect x="{ra_x+5}" y="{ra_y+7}" width="{ra_w}" height="{ra_h}" rx="16" fill="#05080f"/>')
    svg.append(f'<rect x="{ra_x}" y="{ra_y}" width="{ra_w}" height="{ra_h}" rx="16" fill="#14181e" stroke="#3b82f6" stroke-width="2"/>')
    svg.append(f'<text x="{ra_x+30}" y="{ra_y+40}" fill="#3b82f6" font-size="17" font-weight="bold">RA-01SCH · ARKA YÜZ (yazılı taraf)</text>')
    svg.append(f'<text x="{ra_x+30}" y="{ra_y+62}" fill="#94a3b8" font-size="11">Pin adları kartın arkasındaki beyaz yazılarla aynı sırada</text>')
    svg.append(f'<text x="{ra_x+ra_w//2}" y="{ra_y+440}" fill="#ffffff" font-size="22" font-weight="bold" text-anchor="middle">Ra-01SCH</text>')
    svg.append(f'<text x="{ra_x+ra_w//2}" y="{ra_y+470}" fill="#94a3b8" font-size="13" text-anchor="middle">(arka baskı: Ra-01S A518)</text>')

    # Anten Deliği
    svg.append(f'<circle cx="{ra_x+ra_w-25}" cy="{ra_y+105}" r="10" fill="#0f172a" stroke="#d97706" stroke-width="2"/>')
    svg.append(f'<circle cx="{ra_x+ra_w-25}" cy="{ra_y+105}" r="4" fill="#fef08a"/>')

    ra_back_left = [
        ("GND", C_LORA_GND2, True), ("NSS", C_LORA_NSS, True), ("MOSI", C_LORA_MOSI, True), ("MISO", C_LORA_MISO, True),
        ("SCK", C_LORA_SCK, True), ("RXEN", C_LORA_RXEN, True), ("BUSY", C_LORA_BUSY, True), ("GND", C_LORA_GND2, True)
    ]
    ra_back_right = [
        ("ANT", C_UNUSED, False), ("GND", C_LORA_GND, True), ("3V3", C_LORA_VCC, True), ("RST", C_LORA_RST, True),
        ("TXEN", C_BRIDGE, True), ("DIO1", C_LORA_DIO1, True), ("DIO2", C_BRIDGE, True), ("DIO3", C_UNUSED, False)
    ]

    ra_l_coords = {}
    ra_r_coords = {}
    ra_py_start = ra_y + 105
    ra_py_step = (ra_h - 150) / 7

    for i, (name, col, is_conn) in enumerate(ra_back_left):
        px = ra_x + 16
        py = ra_py_start + i * ra_py_step
        ra_l_coords[f"{name}_{i+1}"] = (px, py)
        svg.append(f'<rect x="{px-12}" y="{py-13}" width="24" height="26" rx="5" fill="#0f172a" stroke="#d97706" stroke-width="2"/>')
        svg.append(f'<circle cx="{px}" cy="{py}" r="5" fill="{col}"/>')
        svg.append(f'<text x="{px+22}" y="{py+5}" fill="#ffffff" font-size="13" font-weight="bold">{name}</text>')

    for i, (name, col, is_conn) in enumerate(ra_back_right):
        px = ra_x + ra_w - 16
        py = ra_py_start + i * ra_py_step
        ra_r_coords[f"{name}_{i+1}"] = (px, py)
        svg.append(f'<rect x="{px-12}" y="{py-13}" width="24" height="26" rx="5" fill="#0f172a" stroke="#d97706" stroke-width="2"/>')
        svg.append(f'<circle cx="{px}" cy="{py}" r="5" fill="{col}"/>')
        svg.append(f'<text x="{px-22}" y="{py+5}" fill="#ffffff" font-size="13" font-weight="bold" text-anchor="end">{name}</text>')

    # TXEN ↔ DIO2 Köprüsü
    p_txen = ra_r_coords["TXEN_5"]
    p_dio2 = ra_r_coords["DIO2_7"]
    svg.append(f'<path d="M {p_txen[0]} {p_txen[1]} C {p_txen[0]-120} {p_txen[1]+20}, {p_dio2[0]-120} {p_dio2[1]-20}, {p_dio2[0]} {p_dio2[1]}" fill="none" stroke="{C_BRIDGE}" stroke-width="5"/>')
    svg.append(f'<text x="{p_txen[0]-110}" y="{(p_txen[1]+p_dio2[1])/2-28}" fill="{C_BRIDGE}" font-size="12" font-weight="bold" text-anchor="end">TXEN↔DIO2</text>')
    svg.append(f'<text x="{p_txen[0]-110}" y="{(p_txen[1]+p_dio2[1])/2-13}" fill="{C_BRIDGE}" font-size="11" text-anchor="end">köprü teli</text>')

    # 220 uF kondansatör (3V3 - GND arası, modüle yakın) — belirgin çizim
    p_g2 = ra_r_coords["GND_2"]; p_33 = ra_r_coords["3V3_3"]
    bx, by = 1818, (p_g2[1] + p_33[1]) / 2 - 23
    lx = p_g2[0]
    svg.append(f'<rect x="1690" y="{by-18}" width="{lx-1690-18}" height="128" rx="10" fill="#facc15" fill-opacity="0.08" stroke="#facc15" stroke-width="2" stroke-dasharray="8 5"/>')
    svg.append(f'<path d="M {bx+90} {by+12} L {lx} {by+12} L {lx} {p_g2[1]+13}" fill="none" stroke="#e2e8f0" stroke-width="3"/>')
    svg.append(f'<path d="M {bx+90} {by+34} L {lx} {by+34} L {lx} {p_33[1]-13}" fill="none" stroke="#ef4444" stroke-width="3"/>')
    svg.extend(cap_svg(bx, by))
    svg.append(f'<text x="{bx-10}" y="{by+20}" fill="#facc15" font-size="15" font-weight="bold" text-anchor="end">KONDANSATÖR</text>')
    svg.append(f'<text x="{bx-10}" y="{by+38}" fill="#facc15" font-size="12" text-anchor="end">220 µF · modül üstüne</text>')
    svg.append(f'<text x="{lx-24}" y="{by+92}" fill="#e2e8f0" font-size="11" text-anchor="end">şerit (−) → GND · uzun bacak (+) → 3V3</text>')

    # 5. Aç / Kapa Anahtar
    svg.append(f'<rect x="{sw_x+5}" y="{sw_y+7}" width="{sw_w}" height="{sw_h}" rx="14" fill="#05080f"/>')
    svg.append(f'<rect x="{sw_x}" y="{sw_y}" width="{sw_w}" height="{sw_h}" rx="14" fill="#1e293b" stroke="#f59e0b" stroke-width="2"/>')
    svg.append(f'<text x="{sw_x+18}" y="{sw_y+30}" fill="#f8fafc" font-size="13" font-weight="bold">AÇ / KAPA SÜRGÜLÜ ANAHTAR</text>')
    svg.append(f'<text x="{sw_x+18}" y="{sw_y+48}" fill="#94a3b8" font-size="11">Pil Güç Kontrolü</text>')
    svg.append(f'<rect x="{sw_x+25}" y="{sw_y+60}" width="90" height="36" rx="5" fill="#0f172a" stroke="#475569" stroke-width="2"/>')
    svg.append(f'<rect x="{sw_x+70}" y="{sw_y+58}" width="40" height="36" rx="4" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/>')
    svg.append(f'<text x="{sw_x+90}" y="{sw_y+81}" fill="#0f172a" font-size="13" font-weight="bold" text-anchor="middle">ON</text>')

    sw_pin1 = (sw_x + 150, sw_y + 72)
    sw_pin2 = (sw_x + 215, sw_y + 72)
    svg.append(f'<circle cx="{sw_pin1[0]}" cy="{sw_pin1[1]}" r="7" fill="#0f172a" stroke="#d97706" stroke-width="2"/>')
    svg.append(f'<circle cx="{sw_pin1[0]}" cy="{sw_pin1[1]}" r="4" fill="{C_LIPO_POS}"/>')
    svg.append(f'<text x="{sw_pin1[0]}" y="{sw_pin1[1]+22}" fill="{C_LIPO_POS}" font-size="11" text-anchor="middle">Pil (+)</text>')

    svg.append(f'<circle cx="{sw_pin2[0]}" cy="{sw_pin2[1]}" r="7" fill="#0f172a" stroke="#d97706" stroke-width="2"/>')
    svg.append(f'<circle cx="{sw_pin2[0]}" cy="{sw_pin2[1]}" r="4" fill="{C_SWITCH_BPL}"/>')
    svg.append(f'<text x="{sw_pin2[0]}" y="{sw_pin2[1]+22}" fill="{C_SWITCH_BPL}" font-size="11" text-anchor="middle">B+</text>')

    # Kablo Yolları
    def svg_wire(pts, color, width=4):
        p_str = " ".join([f"{'M' if i==0 else 'L'} {x} {y}" for i, (x, y) in enumerate(pts)])
        svg.append(f'<path d="{p_str}" fill="none" stroke="{'#cbd5e1' if color == '#000000' else '#000000'}" stroke-width="{width+2}" stroke-linecap="round" stroke-linejoin="round"/>')
        svg.append(f'<path d="{p_str}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')

    # LiPo (-)
    p_b_minus = [bat_neg, (bat_neg[0]+60, bat_neg[1]), (bat_neg[0]+60, pm_left_coords[1][1]), pm_left_coords[1]]
    svg_wire(p_b_minus, C_LIPO_NEG, width=5)

    # LiPo (+) -> SW
    p_bat_sw = [bat_pos, (bat_pos[0]+40, bat_pos[1]), (bat_pos[0]+40, 1020), (sw_pin1[0], 1020), sw_pin1]
    svg_wire(p_bat_sw, C_LIPO_POS, width=5)

    # SW -> B+
    p_sw_bplus = [sw_pin2, (sw_pin2[0], 945), (pm_x+pm_w+35, 945), (pm_x+pm_w+35, pm_right_coords[1][1]), pm_right_coords[1]]
    svg_wire(p_sw_bplus, C_SWITCH_BPL, width=5)

    # OLED GND
    p_oled_gnd = [oled_pins["GND"], (oled_pins["GND"][0], oled_pins["GND"][1]+30), (pm_left_coords[5][0]-80, oled_pins["GND"][1]+30), (pm_left_coords[5][0]-80, pm_left_coords[5][1]), pm_left_coords[5]]
    svg_wire(p_oled_gnd, C_OLED_GND, width=4)

    # OLED VCC
    p_oled_vcc = [oled_pins["VCC"], (oled_pins["VCC"][0], oled_pins["VCC"][1]+45), (pm_left_coords[5][0]-60, oled_pins["VCC"][1]+45), (pm_left_coords[5][0]-60, 110), (pm_x+pm_w+50, 110), (pm_x+pm_w+50, pm_right_coords[5][1]), pm_right_coords[5]]
    svg_wire(p_oled_vcc, C_OLED_VCC, width=4)

    # OLED SCL & SDA
    p_oled_scl = [oled_pins["SCL"], (oled_pins["SCL"][0], oled_pins["SCL"][1]+60), (pm_left_coords[11][0]-40, oled_pins["SCL"][1]+60), (pm_left_coords[11][0]-40, pm_left_coords[11][1]), pm_left_coords[11]]
    svg_wire(p_oled_scl, C_OLED_SCL, width=4)

    p_oled_sda = [oled_pins["SDA"], (oled_pins["SDA"][0], oled_pins["SDA"][1]+75), (pm_left_coords[12][0]-20, oled_pins["SDA"][1]+75), (pm_left_coords[12][0]-20, pm_left_coords[12][1]), pm_left_coords[12]]
    svg_wire(p_oled_sda, C_OLED_SDA, width=4)

    # Ra-01SCH arka yüz kabloları
    p_busy = ra_l_coords["BUSY_7"]
    pts_busy = [p_busy, (1320, p_busy[1]), (1320, pm_right_coords[7][1]), pm_right_coords[7]]
    svg_wire(pts_busy, C_LORA_BUSY, width=4)

    p_miso = ra_l_coords["MISO_4"]
    pts_miso = [p_miso, (1300, p_miso[1]), (1300, pm_right_coords[8][1]), pm_right_coords[8]]
    svg_wire(pts_miso, C_LORA_MISO, width=4)

    p_mosi = ra_l_coords["MOSI_3"]
    pts_mosi = [p_mosi, (1280, p_mosi[1]), (1280, pm_right_coords[9][1]), pm_right_coords[9]]
    svg_wire(pts_mosi, C_LORA_MOSI, width=4)

    p_nss = ra_l_coords["NSS_2"]
    pts_nss = [p_nss, (1260, p_nss[1]), (1260, pm_right_coords[10][1]), pm_right_coords[10]]
    svg_wire(pts_nss, C_LORA_NSS, width=4)

    p_sck = ra_l_coords["SCK_5"]
    pts_sck = [p_sck, (1240, p_sck[1]), (1240, pm_right_coords[11][1]), pm_right_coords[11]]
    svg_wire(pts_sck, C_LORA_SCK, width=4)

    p_rxen = ra_l_coords["RXEN_6"]
    pts_rxen = [p_rxen, (1340, p_rxen[1]), (1340, 130), (pm_left_coords[6][0]-50, 130), (pm_left_coords[6][0]-50, pm_left_coords[6][1]), pm_left_coords[6]]
    svg_wire(pts_rxen, C_LORA_RXEN, width=4)

    p_gnd = ra_r_coords["GND_2"]
    pts_gnd = [p_gnd, (ra_x+ra_w+35, p_gnd[1]), (ra_x+ra_w+35, 95), (pm_left_coords[4][0]-70, 95), (pm_left_coords[4][0]-70, pm_left_coords[4][1]), pm_left_coords[4]]
    svg_wire(pts_gnd, C_LORA_GND, width=5)

    p_3v3 = ra_r_coords["3V3_3"]
    pts_3v3 = [p_3v3, (ra_x+ra_w+20, p_3v3[1]), (ra_x+ra_w+20, 150), (pm_x+pm_w+65, 150), (pm_x+pm_w+65, pm_right_coords[5][1]), pm_right_coords[5]]
    svg_wire(pts_3v3, C_LORA_VCC, width=4)

    p_rst = ra_r_coords["RST_4"]
    pts_rst = [p_rst, (ra_x+ra_w+20, p_rst[1]), (ra_x+ra_w+20, pm_y+pm_h+30), (pm_x+pm_w+25, pm_y+pm_h+30), (pm_x+pm_w+25, pm_right_coords[13][1]), pm_right_coords[13]]
    svg_wire(pts_rst, C_LORA_RST, width=4)

    p_dio1 = ra_r_coords["DIO1_6"]
    pts_dio1 = [p_dio1, (ra_x+ra_w+35, p_dio1[1]), (ra_x+ra_w+35, pm_y+pm_h+45), (pm_x+pm_w+40, pm_y+pm_h+45), (pm_x+pm_w+40, pm_right_coords[12][1]), pm_right_coords[12]]
    svg_wire(pts_dio1, C_LORA_DIO1, width=4)

    # Sol sıradaki 2 GND (pin 16 üst, pin 9 alt) -> ProMicro Sağ 3 (GND)
    g16 = ra_l_coords["GND_1"]; g9 = ra_l_coords["GND_8"]; pm_g = pm_right_coords[3]
    bus_x = ra_x - 18
    svg_wire([g9, (bus_x, g9[1]), (bus_x, 300), (pm_x+pm_w+12, 300), (pm_x+pm_w+12, pm_g[1]), pm_g], C_LORA_GND2, width=4)
    svg_wire([g16, (bus_x, g16[1]), (bus_x, 300)], C_LORA_GND2, width=4)
    svg.append(f'<circle cx="{bus_x}" cy="300" r="6" fill="{C_LORA_GND2}"/>')

    # Renk rehberi
    lx, ly = 40, 1100
    svg.append(f'<rect x="{lx}" y="{ly}" width="{w-80}" height="270" rx="12" fill="#1e293b" stroke="#334155" stroke-width="2"/>')
    svg.append(f'<text x="{lx+20}" y="{ly+32}" fill="#ffffff" font-size="15" font-weight="bold">RENK REHBERİ VE KONTROL LİSTESİ</text>')
    legend = [
        (C_LIPO_NEG, "Siyah: Pil (−) → B-"), (C_LIPO_POS, "Bordo: Pil (+) → Anahtar"), (C_SWITCH_BPL, "Kırmızı: Anahtar → B+"),
        (C_LORA_VCC, "Turuncu: Ra 3V3 → VCC"), (C_OLED_VCC, "Pembe: OLED VCC → VCC"), (C_LORA_GND, "Gri: Ra GND (sağ, pin 2) → Sol 4"),
        (C_LORA_GND2, "Koyu gri: Ra sol 2 GND (pin 9+16) → Sağ 3"), (C_OLED_GND, "Arduvaz: OLED GND → Sol 5"), (C_LORA_NSS, "Mavi: NSS → Sağ 10 (113)"),
        (C_LORA_MOSI, "Turkuaz: MOSI → Sağ 9 (115)"), (C_LORA_MISO, "Sarı: MISO → Sağ 8 (002)"), (C_LORA_SCK, "İndigo: SCK → Sağ 11 (111)"),
        (C_LORA_RXEN, "Beyaz: RXEN → Sol 6 (017)"), (C_LORA_BUSY, "Fuşya: BUSY → Sağ 7 (029)"), (C_LORA_DIO1, "Mor: DIO1 → Sağ 12 (010)"),
        (C_LORA_RST, "Altın: RST → Sağ 13 (009)"), (C_OLED_SCL, "Zümrüt: OLED SCL → Sol 11 (011)"), (C_OLED_SDA, "Fıstık: OLED SDA → Sol 12 (104)"),
        (C_BRIDGE, "Kırmızı köprü: TXEN ↔ DIO2 (modül üstünde)"), ("#2563eb", "Mavi gövde: 220 µF kondansatör (3V3 ↔ GND, sarı çerçeve)"),
    ]
    for i, (col, txt) in enumerate(legend):
        cx = lx + 30 + (i % 4) * 500; cy = ly + 65 + (i // 4) * 30
        svg.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{col}" stroke="#ffffff" stroke-width="1"/>')
        svg.append(f'<text x="{cx+16}" y="{cy+5}" fill="#cbd5e1" font-size="13">{txt}</text>')
    svg.append(f'<text x="{lx+20}" y="{ly+250}" fill="#fca5a5" font-size="13" font-weight="bold">Anten takılı değilken asla güç verme · LoRa ve OLED yalnızca VCC (3.3 V) pinine, RAW/B+ pinine asla · USB takılıyken lehim yapma</text>')

    svg.append('</svg>')

    import os
    out_svg = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sistem_kablolama.svg')
    with open(out_svg, 'w', encoding='utf-8') as f:
        f.write('\n'.join(svg))
    print("SVG generated successfully:", out_svg)

if __name__ == '__main__':
    generate_svg()
