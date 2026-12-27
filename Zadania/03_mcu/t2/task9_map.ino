void setup() {
  Serial.begin(9600);
  Serial.println(map(300, 0, 1023, 0, 100));
  Serial.println(map(512, 0, 1023, 0, 255));
  Serial.println(map(1023, 0, 1023, 0, 255));
  Serial.println(map(800, 200, 900, 0, 100));
  Serial.println(map(100, 200, 900, 0, 100));
  Serial.println(map(constrain(100, 200, 900), 200, 900, 0, 100));
}

void loop() {}
