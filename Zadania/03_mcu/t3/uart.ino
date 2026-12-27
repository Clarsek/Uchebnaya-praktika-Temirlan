void setup() {
  pinMode(13, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  if (Serial.available() == 0) return;
  String command = Serial.readStringUntil('\n');
  command.trim();
  if (command == "LED ON") {
    digitalWrite(13, HIGH);
    Serial.println("OK");
  } else if (command == "LED OFF") {
    digitalWrite(13, LOW);
    Serial.println("OK");
  } else if (command == "STATUS") {
    Serial.println(digitalRead(13) ? "LED=ON" : "LED=OFF");
  } else {
    Serial.println("ERR");
  }
}
