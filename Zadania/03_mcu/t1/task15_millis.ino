unsigned long previous = 0;
bool ledOn = false;

void setup() {
  pinMode(13, OUTPUT);
}

void loop() {
  if (millis() - previous >= 500) {
    previous += 500;
    ledOn = !ledOn;
    digitalWrite(13, ledOn);
  }
}
