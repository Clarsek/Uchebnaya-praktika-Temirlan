const int BUTTON = 2, LED = 13;
int lastReading = HIGH, state = HIGH;
unsigned long changedAt = 0, pressedAt = 0, blinkAt = 0;
bool ledOn = false, blinking = false;

void setup() {
  pinMode(BUTTON, INPUT_PULLUP);
  pinMode(LED, OUTPUT);
}

void loop() {
  int reading = digitalRead(BUTTON);
  if (reading != lastReading) changedAt = millis();
  lastReading = reading;
  if (millis() - changedAt >= 50 && reading != state) {
    state = reading;
    if (state == LOW) {
      pressedAt = millis();
    } else if (millis() - pressedAt >= 1000) {   // долгое нажатие
      blinking = true;
    } else {                                     // короткое нажатие
      blinking = false;
      ledOn = !ledOn;
    }
  }
  if (blinking && millis() - blinkAt >= 500) {
    blinkAt = millis();
    ledOn = !ledOn;
  }
  digitalWrite(LED, ledOn);
}
