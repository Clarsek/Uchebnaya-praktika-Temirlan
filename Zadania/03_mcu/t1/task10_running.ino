const int ORDER[] = {8, 9, 10, 11, 10, 9};   // один цикл без повторов краёв

void setup() {
  for (int pin = 8; pin <= 11; pin++) pinMode(pin, OUTPUT);
}

void loop() {
  for (int i = 0; i < 6; i++) {
    digitalWrite(ORDER[i], HIGH);
    delay(200);
    digitalWrite(ORDER[i], LOW);
  }
}
