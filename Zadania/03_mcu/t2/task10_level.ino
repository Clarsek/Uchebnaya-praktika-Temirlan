void setup() {
  for (int pin = 8; pin <= 11; pin++) pinMode(pin, OUTPUT);
}

void loop() {
  int count = min(analogRead(A0) / 205, 4);
  for (int i = 0; i < 4; i++) digitalWrite(8 + i, i < count);
  delay(100);
}
