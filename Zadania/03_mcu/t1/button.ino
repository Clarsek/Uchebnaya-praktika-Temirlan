const int BUTTON = 2, LED = 13;
int lastReading = HIGH, state = HIGH;
unsigned long changedAt = 0;
int presses = 0;
bool ledOn = false;

void setup() {
  pinMode(BUTTON, INPUT_PULLUP);
  pinMode(LED, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  int reading = digitalRead(BUTTON);
  if (reading != lastReading) changedAt = millis();
  if (millis() - changedAt >= 50 && reading != state) {   // защита от дребезга
    state = reading;
    if (state == LOW) {                                   // нажатие
      presses++;
      ledOn = !ledOn;
      digitalWrite(LED, ledOn);
      Serial.print("Нажатий: ");
      Serial.print(presses);
      Serial.println(ledOn ? ", LED=ON" : ", LED=OFF");
    }
  }
  lastReading = reading;
}
