const int RED = 8, YELLOW = 9, GREEN = 10;

void light(int pin, unsigned long ms) {
  digitalWrite(pin, HIGH);
  delay(ms);
  digitalWrite(pin, LOW);
}

void setup() {
  pinMode(RED, OUTPUT);
  pinMode(YELLOW, OUTPUT);
  pinMode(GREEN, OUTPUT);
}

void loop() {
  light(GREEN, 4000);
  light(YELLOW, 1000);
  light(RED, 5000);
}
