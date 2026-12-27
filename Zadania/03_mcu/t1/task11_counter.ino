void setup() {
  for (int pin = 8; pin <= 11; pin++) pinMode(pin, OUTPUT);
}

void loop() {
  for (int n = 0; n <= 15; n++) {
    for (int bit = 0; bit < 4; bit++) digitalWrite(8 + bit, bitRead(n, bit));
    delay(500);
  }
}
