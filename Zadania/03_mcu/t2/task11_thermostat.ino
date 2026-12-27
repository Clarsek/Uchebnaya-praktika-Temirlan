bool heaterOn = false;

void setup() {
  pinMode(13, OUTPUT);             // светодиод вместо нагревателя
  Serial.begin(9600);
}

void loop() {
  float t = (analogRead(A1) * 5.0 / 1023 - 0.5) * 100;
  if (t < 20.0) heaterOn = true;
  else if (t >= 22.0) heaterOn = false;
  digitalWrite(13, heaterOn);
  Serial.print(t, 2);
  Serial.println(heaterOn ? " C ON" : " C OFF");
  delay(1000);
}
