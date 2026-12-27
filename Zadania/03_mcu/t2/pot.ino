void setup() {
  pinMode(9, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  int raw = analogRead(A0);
  float volts = raw * 5.0 / 1023;
  int pwm = map(raw, 0, 1023, 0, 255);
  analogWrite(9, pwm);
  Serial.print(raw);
  Serial.print("  ");
  Serial.print(volts, 3);
  Serial.print(" V  PWM=");
  Serial.println(pwm);
  delay(500);
}
