#include <SPI.h>

const int LATCH = 10;   // ST_CP; DS = D11, SH_CP = D13

void show(byte value) {
  digitalWrite(LATCH, LOW);
  SPI.transfer(value);
  digitalWrite(LATCH, HIGH);
}

void setup() {
  pinMode(LATCH, OUTPUT);
  SPI.begin();
}

void loop() {
  for (int i = 0; i <= 255; i++) {
    show(i);
    delay(100);
  }
  show(0b10101010);
  delay(2000);
}
