#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);   // адрес, найденный сканером

void scan() {
  for (byte address = 1; address < 127; address++) {
    Wire.beginTransmission(address);
    if (Wire.endTransmission() == 0) {
      Serial.print("Найдено устройство: 0x");
      Serial.println(address, HEX);
    }
  }
}

void setup() {
  Serial.begin(9600);
  Wire.begin();
  scan();
  lcd.init();
  lcd.backlight();
  lcd.print("T=24.8 C");
  lcd.setCursor(0, 1);
  lcd.print("H=52 %");
}

void loop() {}
