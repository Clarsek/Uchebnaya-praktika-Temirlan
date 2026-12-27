void setup() {
  for (int pin = 8; pin <= 10; pin++) pinMode(pin, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  if (Serial.available() == 0) return;
  String line = Serial.readStringUntil('\n');
  line.trim();
  int pin, value;
  char extra;
  // ровно два числа после SET
  if (sscanf(line.c_str(), "SET %d %d%c", &pin, &value, &extra) == 2 &&
      pin >= 8 && pin <= 10 && value >= 0 && value <= 255) {
    analogWrite(pin, value);   // на Uno у D8 ШИМ нет: значения от 128 дают HIGH
    Serial.println("OK: D" + String(pin) + " = " + String(value));
  } else {
    Serial.println("ERR");
  }
}
