#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);
const String TEXT = "Smart teplica";   // 13 символов; кириллицы в дисплее нет

void setup() {
  lcd.init();
  lcd.backlight();
}

void loop() {
  String line = "                " + TEXT + "                ";
  for (int shift = 1; shift <= 16 + 13; shift++) {
    lcd.setCursor(0, 0);
    lcd.print(line.substring(shift, shift + 16));
    delay(300);
  }
}
