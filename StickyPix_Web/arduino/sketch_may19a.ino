#include "GxEPD2_BW.h"
#include "BluetoothSerial.h"

#include <GxEPD2_BW.h>
#include <GxEPD2_3C.h>
#include <GxEPD2_4C.h>
#include <GxEPD2_7C.h>
#include <Fonts/FreeMonoBold9pt7b.h>

// select the display class and display driver class in the following file (new style):
#include "GxEPD2_display_selection_new_style.h"

// or select the display constructor line in one of the following files (old style):
#include "GxEPD2_display_selection.h"
#include "GxEPD2_display_selection_added.h"

#include <HardwareSerial.h>

void setup() {
  // put your setup code here, to run once:
  Serial.begin(115200);
}

void updateText(const String& text)
{
  display.init(115200, true, 2, false); 
  display.setRotation(1);
  display.setFont(&FreeMonoBold9pt7b);
  display.setTextColor(GxEPD_BLACK);
  int16_t tbx, tby; uint16_t tbw, tbh;
  display.getTextBounds(text.c_str(), 0, 0, &tbx, &tby, &tbw, &tbh);
  // center the bounding box by transposition of the origin:
  uint16_t x = ((display.width() - tbw) / 2) - tbx;
  uint16_t y = ((display.height() - tbh) / 2) - tby;
  display.setFullWindow();
  display.firstPage();

  do
  {
    display.fillScreen(GxEPD_WHITE);
    display.setCursor(x, y);
    display.print(text.c_str());
  }
  while (display.nextPage());
}

void loop() {
  // put your main code here, to run repeatedly:
  if (Serial.available() > 0) {
    String text = Serial.readStringUntil('\n'); //receives text data
    updateText(text);
  }
}
