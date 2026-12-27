void setup() {
  Serial.begin(9600);
}

void loop() {
  long sum = 0;
  for (int i = 0; i < 5; i++) {
    sum += analogRead(A0);
    delay(10);
  }
  Serial.println(sum / 5);
  delay(500);
}
