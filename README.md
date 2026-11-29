# mFkMesch

**Düşük maliyetli DIY Meshtastic düğüm cihazı: ProMicro nRF52840 + Ai-Thinker Ra-01SCH (LLCC68)**

**Türkçe** | [English](README.en.md)

mFkMesch, Türkiye'de kolaylıkla temin edilebilen hazır modüllerin kablo ile birleştirilmesiyle üretilen bir [Meshtastic](https://meshtastic.org) düğüm cihazıdır. Özel baskı devre kartı (PCB) gerektirmez. Proje; donanım tasarımını, özel firmware'i, montaj ve kurulum dokümanlarını içerir.

> [!CAUTION]
> **Cihaz, tüm sistemin lehimlenmesi ve bağlantıların kontrolü tamamlanmadan çalıştırılmamalıdır.**
>
> **Anten takılı değilken cihaza kesinlikle enerji verilmemelidir.** Antensiz çalıştırma, LoRa modülünde kalıcı hasara yol açabilir.
>
> Tek istisna: firmware, LoRa modülü ve diğer bileşenler lehimlenmeden önce yalnızca ProMicro kartına USB üzerinden yüklenebilir.

![Sistem kablolama şeması](diagram/sistem_kablolama.png)

## Proje gerekçesi

Meshtastic DIY cihazlarında yaygın olarak kullanılan SX1262 tabanlı LoRa modülleri (Ra-01SH, E22-900M22S) Türkiye'de stokta bulunmamaktadır. Yurt içinde temin edilebilen Ai-Thinker Ra-01SCH modülü ise LLCC68 çipini kullanır.

Standart Meshtastic firmware'i, RadioLib kütüphanesindeki bir sınırlama nedeniyle LLCC68 çipinde varsayılan **LongFast** modunu (SF11 / 250 kHz) çalıştıramaz. Bu proje kapsamında geliştirilen firmware söz konusu sınırlamayı kaldırır ve ayrıca **Türkçe OLED arayüzü** sunar.

## Proje durumu

| Kalem | Durum |
|---|---|
| Donanım tasarımı ve kablolama şeması | Tamamlandı |
| Özel firmware (LLCC68 LongFast desteği, Türkçe arayüz) | Tamamlandı |
| Üretim | 2 cihaz üretildi |
| Haberleşme testi (29.11.2026) | Başarılı: iki cihaz LongFast modunda birbirini doğrudan görmekte ve mesajlaşmaktadır (SNR 5 dB) |

## Malzeme listesi

| Bileşen | Adet / cihaz | Birim fiyat (Kasım 2026) | Gereklilik |
|---|---|---|---|
| SuperMini / ProMicro nRF52840 (nice!nano bootloader) | 1 | 538,47 TL | Zorunlu |
| Ai-Thinker Ra-01SCH (LLCC68), 868 MHz, IPEX | 1 | 284,72 TL | Zorunlu |
| EBYTE TX915-FPC-4510 868 MHz IPEX anten | 1 | 149,06 TL | Zorunlu |
| 0,96" SSD1306 I2C OLED ekran (4 pin) | 1 | 237,50 TL | Zorunlu |
| 220 µF 25 V elektrolitik kondansatör | 1 | 57,00 TL | Zorunlu |
| 3,7 V LiPo pil (500–1000 mAh, 1S) | 1 | Tedarikçiye göre | Pil ile kullanım için |
| SS12D00 mini sürgülü aç/kapa anahtarı (3 bacak) | 1 | Tedarikçiye göre | Pil ile kullanım için |
| 1 MΩ + 1,5 MΩ direnç | 1 + 1 | Tedarikçiye göre | İsteğe bağlı (pil ölçümü) |
| 6×6 mm buton | 1 | Tedarikçiye göre | İsteğe bağlı |
| 30 AWG bağlantı kablosu | 1 makara | Tedarikçiye göre | Zorunlu |

Ana bileşenlerin cihaz başına maliyeti **1.266,75 TL**'dir.

**Harcama kaydı (2 cihaz, kargo dahil):**

| Tarih | Sipariş | Tutar (TL) |
|---|---|---|
| 23.11.2026 | ProMicro nRF52840 × 2 | 1.076,94 |
| 23.11.2026 | Ra-01SCH × 2 | 809,45 |
| 23.11.2026 | TX915-FPC-4510 anten × 2 | 438,10 |
| 24.11.2026 | OLED × 2, 220 µF kondansatör × 2 | 589,00 |
| | **Toplam** | **2.913,49** |

Ayrıntılar için: [docs/01_ALISVERIS.docx](docs/01_ALISVERIS.docx), [bom/BOM.xlsx](bom/BOM.xlsx).

### Satın alma notları

- ProMicro kartın üzerinde **nRF52840** ibaresi bulunmalıdır. ATmega32U4 tabanlı "Pro Micro" kartlar uyumlu değildir.
- Model adı **-P** ile biten Ra-01SCH-P (yüksek güç) sürümü uyumlu değildir.
- Anten **868 MHz** ve **IPEX / U.FL** uçlu olmalıdır.

## Bağlantı şeması

Referans şema: [diagram/sistem_kablolama.png](diagram/sistem_kablolama.png) ([SVG](diagram/sistem_kablolama.svg)). Pin yerleşimi Meshtastic'in standart **"NRF52 Pro-micro DIY"** cihaz tanımıyla aynıdır.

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
| TXEN | DIO2 ile köprülenir (RF anahtarı) |
| VCC (LoRa ve OLED) | VCC (3,3 V) |
| OLED SCL / SDA | P0.11 / P1.04 |

**Güç:** Cihaz USB veya 3,7 V LiPo pil ile çalışır. Pilin artı ucu SS12D00 anahtar üzerinden **B+**, eksi ucu **B-** pinine bağlanır. ProMicro üzerindeki şarj devresi, USB bağlıyken pili şarj eder. Şarj sırasında anahtar açık konumda olmalıdır.

**Montaj uyarıları:**
- LoRa modülü ve ekran yalnızca **VCC (3,3 V)** pinine bağlanır; RAW / B+ pinine bağlanmaz.
- Anten takılı değilken cihaza enerji verilmez.
- Montaj sonrasında, USB bağlanmadan önce VCC–GND arasında kısa devre kontrolü yapılır.
- SuperMini kartlarda kablolar kart üzerindeki **pin etiketlerine** göre eşleştirilir. Şema kartın ön yüzünü göstermektedir.

Ayrıntılı montaj: [docs/02B_KOLAY_BAGLANTI.docx](docs/02B_KOLAY_BAGLANTI.docx), [docs/03_LEHIM_ADIMLARI.docx](docs/03_LEHIM_ADIMLARI.docx). Kutu şablonu: [diagram/kutu_sablonu.pdf](diagram/kutu_sablonu.pdf).

## Firmware yükleme

Derlenmiş dosyalar [firmware/cikti/](firmware/cikti/) klasöründedir:

| Dosya | Kullanım |
|---|---|
| `mfk_promicro_llcc68_seri_dfu.zip` | COM portu üzerinden yükleme (önerilen) |
| `mfk_promicro_llcc68.uf2` | Sürükle-bırak yükleme |

1. Kartı USB ile bilgisayara bağlayın. `NICENANO` sürücüsü görünmezse **RST** ve **GND** pinlerini iki kez hızlıca kısa devre edin.
2. **COM portu ile yükleme (önerilen):**
   ```powershell
   python -m pip install --user adafruit-nrfutil
   python -m nordicsemi dfu serial --package mfk_promicro_llcc68_seri_dfu.zip -p COM3 -b 115200 --singlebank --touch 1200
   ```
   `COM3` yerine Aygıt Yöneticisi'nde görünen port numarasını yazın. "Device programmed." mesajı yüklemenin tamamlandığını gösterir.
3. **Sürükle-bırak ile yükleme:** `.uf2` dosyasını `NICENANO` sürücüsüne kopyalayın.
4. Meshtastic uygulamasından Bluetooth ile bağlanın. Eşleştirme PIN'i cihaz ekranında görüntülenir.
5. **Region: EU_868** ve **Modem Preset: LongFast** ayarlarını yapın.

Ayrıntılı kurulum: [docs/04_FIRMWARE.docx](docs/04_FIRMWARE.docx).

## Sorun giderme

| Belirti | Neden ve çözüm |
|---|---|
| Yeni kartta ekran boş, kart bilgisayarda görünmüyor | Kartlar üreticiden yalnızca bootloader ile gelir. Arıza değildir. RST–GND iki kez kısa devre edilir ve firmware yüklenir. |
| Mavi LED sürekli yanıp sönüyor, ekran boş | Kart bootloader modundadır. Firmware yeniden yüklenir. |
| `.uf2` kopyalandı, kart yeniden başlamıyor | Bazı Windows bilgisayarlarda UF2 kopyalama işlemi tamamlanmadan durabilir (~0xAC000). Firmware COM portu üzerinden yüklenir. |
| Telefonda PIN penceresi açılıp hemen kapanıyor | Telefonda eski bir Bluetooth eşleştirme kaydı bulunmaktadır. Android Bluetooth ayarlarından "Meshtastic" ile başlayan kayıtlar silinir ve eşleştirme uygulama üzerinden yeniden başlatılır. |
| Kırmızı LED sürekli yanıyor | Şarj göstergesidir, normaldir. |
| Ekranda "Uydu yok" ibaresi | Cihazda GPS modülü bulunmamaktadır, normaldir. |
| Ekran bir süre sonra kapanıyor | Güç tasarrufu özelliğidir. Yeni mesaj geldiğinde ekran açılır. |
| Critical Error / radyo bulunamadı | Kablolama kontrol edilir; sorun sürerse Modem Preset **MediumFast** olarak denenir. |
| Hiçbir cihaz görünmüyor | Region, Modem Preset ve anten kontrol edilir. Cihaz bilgisayardan uzak, yüksek ve pencereye yakın bir konuma yerleştirilir. |

Test ve kabul prosedürü: [docs/05_TEST.docx](docs/05_TEST.docx).

## Firmware'in kaynaktan derlenmesi

Firmware, Meshtastic **v2.7.26** (commit `54e0d8d`) sürümüne derleme sırasında otomatik uygulanan iki betikle oluşturulur. Meshtastic kaynak kodu bu depoya dahil değildir.

| Dosya | İşlev |
|---|---|
| [firmware/yama/llcc68_unlock.py](firmware/yama/llcc68_unlock.py) | RadioLib'deki LLCC68 SF sınırlamasını kaldırır (`LLCC68::setSpreadingFactor` → `SX1262::setSpreadingFactor`). |
| [firmware/yama/turkce_ekran.py](firmware/yama/turkce_ekran.py) | OLED arayüzünü Türkçeleştirir; Türkçe fontu ve UTF-8 eşlemesini ekler. |
| [firmware/yama/turkce_font_uret.py](firmware/yama/turkce_font_uret.py) | ArialMT fontlarına Ğ ğ İ ı Ş ş karakterlerini ekler (Windows-1254 yerleşimi). |
| [firmware/variant/mfk_promicro_llcc68/](firmware/variant/mfk_promicro_llcc68/platformio.ini) | PlatformIO derleme ortamı (`mfk_promicro_llcc68`). |

Depodaki `firmware` klasöründe, PowerShell ile:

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

`PLATFORMIO_WORKSPACE_DIR` ayarı, Windows dosya yolu uzunluk sınırına takılmamak için kullanılır. Türkçe arayüz istenmiyorsa `platformio.ini` dosyasından `-D OLED_TR` ve `turkce_ekran.py` satırları kaldırılır.

## Teknik not

LLCC68 çipinin SF11 / 250 kHz ayarında çalıştırılması üretici (Semtech) veri sayfasının dışındadır. Çip SX1262 ile aynı ailedendir; bu ayarda çalışması iki cihazla doğrulanmıştır, ancak üretici garantisi kapsamında değildir. Alternatif olarak standart "NRF52 Pro-micro DIY" firmware'i **MediumFast** modunda kullanılabilir.

## Dokümanlar

| Doküman | İçerik |
|---|---|
| [docs/01_ALISVERIS.docx](docs/01_ALISVERIS.docx) | MFK-DIY-01 · Malzeme tedarik listesi ve harcama kaydı |
| [docs/02_BAGLANTI.docx](docs/02_BAGLANTI.docx) | MFK-DIY-02 · Bağlantı şeması |
| [docs/02B_KOLAY_BAGLANTI.docx](docs/02B_KOLAY_BAGLANTI.docx) | MFK-DIY-02B · Adım adım kablolama rehberi |
| [docs/03_LEHIM_ADIMLARI.docx](docs/03_LEHIM_ADIMLARI.docx) | MFK-DIY-03 · Montaj talimatı |
| [docs/04_FIRMWARE.docx](docs/04_FIRMWARE.docx) | MFK-DIY-04 · Yazılım kurulum talimatı |
| [docs/05_TEST.docx](docs/05_TEST.docx) | MFK-DIY-05 · Test ve kabul prosedürü |
| [firmware/FIRMWARE_OKU_BENI.docx](firmware/FIRMWARE_OKU_BENI.docx) | MFK-DIY-FW · Özel firmware açıklaması |
| [bom/BOM.xlsx](bom/BOM.xlsx) | Malzeme listesi (BOM) |

## Kaynaklar

- [Meshtastic firmware](https://github.com/meshtastic/firmware): "NRF52 Pro-micro DIY" cihaz tanımı
- [RadioLib](https://github.com/jgromes/RadioLib)
- ThingPulse ESP8266/ESP32 OLED SSD1306 kütüphanesi ve ArialMT fontları
- [schematrix/meschy](https://github.com/schematrix/meschy): referans PCB tasarımı

## Lisans

Firmware yamaları ve derlenmiş firmware dosyaları Meshtastic'ten türetildiği için **GPL-3.0** lisansı altındadır ([LICENSE](LICENSE)). Dokümanlar ve şemalar **CC BY-SA 4.0** lisansı ile paylaşılmaktadır.

© 2026 mFk Games
