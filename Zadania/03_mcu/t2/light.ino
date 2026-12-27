bool lampOn = false;

void setup() {
  pinMode(13, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  int value = analogRead(A2);
  if (value < 300) lampOn = true;        // темно
  else if (value > 400) lampOn = false;  // светло
  digitalWrite(13, lampOn);
  Serial.print(value);
  Serial.println(lampOn ? " ON" : " OFF");
  delay(500);
}
