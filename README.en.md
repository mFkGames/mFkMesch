# mFkMesch

**Low-cost DIY Meshtastic node: ProMicro nRF52840 + Ai-Thinker Ra-01SCH (LLCC68)**

[Türkçe](README.md) | **English**

mFkMesch is a [Meshtastic](https://meshtastic.org) node built by wiring together off-the-shelf modules that are readily available in Turkey. It does not require a custom printed circuit board (PCB). The project covers the hardware design, a custom firmware, and the assembly and setup documentation.

> [!CAUTION]
> **Do not power the device until the entire system has been soldered and all connections have been checked.**
>
> **Never power the device without the antenna attached.** Operating without an antenna may permanently damage the LoRa module.
>
> The only exception: the firmware may be flashed over USB to the bare ProMicro board before the LoRa module and other components are soldered.

![System wiring diagram](diagram/sistem_kablolama.png)

## Background

SX1262-based LoRa modules commonly used in DIY Meshtastic nodes (Ra-01SH, E22-900M22S) are not stocked in Turkey. The locally available Ai-Thinker Ra-01SCH module uses the LLCC68 chip.

Because of a limit enforced by the RadioLib library, the stock Meshtastic firmware cannot run the default **LongFast** preset (SF11 / 250 kHz) on the LLCC68. The firmware developed in this project removes that limit and also provides a **Turkish OLED user interface**.

## Project status

| Item | Status |
|---|---|
| Hardware design and wiring diagram | Complete |
| Custom firmware (LLCC68 LongFast support, Turkish UI) | Complete |
| Production | 2 units built |
| Communication test (2026-11-29) | Passed: both units hear each other directly on LongFast and exchange messages (SNR 5 dB) |

## Bill of materials

| Component | Qty / unit | Unit price (Nov 2026) | Requirement |
|---|---|---|---|
| SuperMini / ProMicro nRF52840 (nice!nano bootloader) | 1 | 538.47 TRY | Required |
| Ai-Thinker Ra-01SCH (LLCC68), 868 MHz, IPEX | 1 | 284.72 TRY | Required |
| EBYTE TX915-FPC-4510 868 MHz IPEX antenna | 1 | 149.06 TRY | Required |
| 0.96" SSD1306 I2C OLED display (4-pin) | 1 | 237.50 TRY | Required |
| 220 µF 25 V electrolytic capacitor | 1 | 57.00 TRY | Required |
| 3.7 V LiPo battery (500–1000 mAh, 1S) | 1 | Varies by supplier | For battery operation |
| SS12D00 mini slide switch (3-pin) | 1 | Varies by supplier | For battery operation |
| 1 MΩ + 1.5 MΩ resistors | 1 + 1 | Varies by supplier | Optional (battery sensing) |
| 6×6 mm push button | 1 | Varies by supplier | Optional |
| 30 AWG hookup wire | 1 spool | Varies by supplier | Required |

The main components cost **1,266.75 TRY per unit**.

**Expense record (2 units, shipping included):**

| Date | Order | Amount (TRY) |
|---|---|---|
| 2026-11-23 | ProMicro nRF52840 × 2 | 1,076.94 |
| 2026-11-23 | Ra-01SCH × 2 | 809.45 |
| 2026-11-23 | TX915-FPC-4510 antenna × 2 | 438.10 |
| 2026-11-24 | OLED × 2, 220 µF capacitor × 2 | 589.00 |
| | **Total** | **2,913.49** |

### Purchasing notes

- The ProMicro board must be marked **nRF52840**. ATmega32U4-based "Pro Micro" boards are not compatible.
- The high-power Ra-01SCH-P variant (model name ending in **-P**) is not compatible.
- The antenna must be **868 MHz** with an **IPEX / U.FL** connector.

## Wiring

Reference diagram: [diagram/sistem_kablolama.png](diagram/sistem_kablolama.png) ([SVG](diagram/sistem_kablolama.svg)). The pinout is identical to Meshtastic's stock **"NRF52 Pro-micro DIY"** variant.

| Ra-01SCH / OLED | ProMicro nRF52840 |
|---|---|
| NSS | P1.13 |
| MOSI | P1.15 |
| MISO | P0.02 |
| SCK | P1.11 |
| BUSY | P0.29 |
| DIO1 | P0.10 |
| NRST | P0.09 |
| RXEN | P0.17 |
| TXEN | Bridged to DIO2 (RF switch) |
| VCC (LoRa and OLED) | VCC (3.3 V) |
| OLED SCL / SDA | P0.11 / P1.04 |

**Power:** The device runs from USB or from a 3.7 V LiPo battery. The battery positive lead connects to **B+** through the SS12D00 switch, and the negative lead connects to **B-**. The ProMicro's on-board charger charges the battery while USB is connected. The switch must be in the on position while charging.

**Assembly precautions:**
- The LoRa module and the display connect only to the **VCC (3.3 V)** pin, never to RAW / B+.
- Never power the device without the antenna attached.
- After assembly, check for a short circuit between VCC and GND before connecting USB.
- On SuperMini boards, match the wires to the **pin labels** printed on the board. The diagram shows the front side.

Enclosure template: [diagram/kutu_sablonu.pdf](diagram/kutu_sablonu.pdf).

## Flashing the firmware

Prebuilt files are in [firmware/cikti/](firmware/cikti/):

| File | Use |
|---|---|
| `mfk_promicro_llcc68_seri_dfu.zip` | Flashing over the COM port (recommended) |
| `mfk_promicro_llcc68.uf2` | Drag-and-drop flashing |

1. Connect the board to the computer over USB. If no `NICENANO` drive appears, short **RST** to **GND** twice in quick succession.
2. **Flashing over the COM port (recommended):**
   ```powershell
   python -m pip install --user adafruit-nrfutil
   python -m nordicsemi dfu serial --package mfk_promicro_llcc68_seri_dfu.zip -p COM3 -b 115200 --singlebank --touch 1200
   ```
   Replace `COM3` with the port shown in Device Manager. The message "Device programmed." indicates that flashing is complete.
3. **Drag-and-drop flashing:** copy the `.uf2` file to the `NICENANO` drive.
4. Connect from the Meshtastic app over Bluetooth. The pairing PIN is shown on the device's display.
5. Set **Region: EU_868** and **Modem Preset: LongFast**.

## Troubleshooting

| Symptom | Cause and remedy |
|---|---|
| New board: blank display, not detected by the computer | Boards ship with a bootloader only. This is not a fault. Short RST to GND twice and flash the firmware. |
| Blue LED blinks continuously, display blank | The board is in bootloader mode. Flash the firmware again. |
| `.uf2` copied but the board does not reboot | On some Windows computers the UF2 copy stalls before completion (~0xAC000). Flash over the COM port instead. |
| Phone PIN dialog opens and closes immediately | A stale Bluetooth bond exists on the phone. Remove all entries starting with "Meshtastic" in Android Bluetooth settings and pair again from the app. |
| Red LED stays on | Charge indicator; normal. |
| Display shows "Uydu yok" (no satellites) | The device has no GPS module; normal. |
| Display turns off after a while | Power-saving feature. The display turns on when a new message arrives. |
| Critical Error / radio not found | Check the wiring; if the problem persists, try the **MediumFast** preset. |
| No other nodes visible | Check Region, Modem Preset and the antenna. Place the device away from the computer, high up and near a window. |

## Building the firmware from source

The firmware is Meshtastic **v2.7.26** (commit `54e0d8d`) with two scripts applied automatically at build time. Meshtastic's source code is not included in this repository.

| File | Function |
|---|---|
| [firmware/yama/llcc68_unlock.py](firmware/yama/llcc68_unlock.py) | Removes RadioLib's LLCC68 SF limit (`LLCC68::setSpreadingFactor` → `SX1262::setSpreadingFactor`). |
| [firmware/yama/turkce_ekran.py](firmware/yama/turkce_ekran.py) | Translates the OLED UI into Turkish and adds the Turkish font and UTF-8 mapping. |
| [firmware/yama/turkce_font_uret.py](firmware/yama/turkce_font_uret.py) | Adds the Ğ ğ İ ı Ş ş glyphs to the ArialMT fonts (Windows-1254 layout). |
| [firmware/variant/mfk_promicro_llcc68/](firmware/variant/mfk_promicro_llcc68/platformio.ini) | PlatformIO build environment (`mfk_promicro_llcc68`). |

In PowerShell, from the repository's `firmware` folder:

```powershell
git clone https://github.com/meshtastic/firmware.git kaynak
```
```powershell
cd kaynak; git checkout 54e0d8d0ab2ff56b3a9ce967e53f79e49af560fb; git submodule update --init
```
```powershell
Copy-Item -Recurse ..\variant\mfk_promicro_llcc68 variants\nrf52840\diy\
```
```powershell
python -m pip install --user platformio
```
```powershell
$env:PLATFORMIO_WORKSPACE_DIR = "$env:USERPROFILE\.platformio\mfk"; pio run -e mfk_promicro_llcc68
```

`PLATFORMIO_WORKSPACE_DIR` avoids the Windows path-length limit. To build without the Turkish UI, remove the `-D OLED_TR` and `turkce_ekran.py` lines from `platformio.ini`.

## Technical note

Operating the LLCC68 at SF11 / 250 kHz is outside the manufacturer's (Semtech) datasheet. The chip belongs to the same family as the SX1262; operation at this setting has been verified with two units but is not covered by the manufacturer. Alternatively, the stock "NRF52 Pro-micro DIY" firmware can be used with the **MediumFast** preset.

## Documentation

Detailed documents are provided in Turkish (Word format) in the [docs/](docs/) folder, together with [firmware/FIRMWARE_OKU_BENI.docx](firmware/FIRMWARE_OKU_BENI.docx) and [bom/BOM.xlsx](bom/BOM.xlsx).

## References

- [Meshtastic firmware](https://github.com/meshtastic/firmware): "NRF52 Pro-micro DIY" variant
- [RadioLib](https://github.com/jgromes/RadioLib)
- ThingPulse ESP8266/ESP32 OLED SSD1306 library and ArialMT fonts
- [schematrix/meschy](https://github.com/schematrix/meschy): reference PCB design

## License

The firmware patches and compiled firmware files are derived from Meshtastic and are licensed under **GPL-3.0** ([LICENSE](LICENSE)). The documents and diagrams are licensed under **CC BY-SA 4.0**.

© 2026 mFk Games
