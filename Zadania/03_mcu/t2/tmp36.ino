void setup() {
  Serial.begin(9600);
}

void loop() {
  float volts = analogRead(A1) * 5.0 / 1023;
  float celsius = (volts - 0.5) * 100;
  Serial.print(celsius, 2);
  Serial.println(" C");
  delay(1000);
}
