// mFk Games - otomatik uretildi (yama/turkce_font_uret.py), elle degistirme
#ifndef OLEDDISPLAYFONTSTR_h
#define OLEDDISPLAYFONTSTR_h

#ifdef ARDUINO
#include <Arduino.h>
#elif __MBED__
#define PROGMEM
#endif
extern const uint8_t ArialMT_Plain_10_TR[] PROGMEM;
extern const uint8_t ArialMT_Plain_16_TR[] PROGMEM;
extern const uint8_t ArialMT_Plain_24_TR[] PROGMEM;
#endif
