void setup() {
  pinMode(9, OUTPUT);
}

void loop() {
  for (int v = 0; v < 255; v += 5) {   // 51 шаг вверх
    analogWrite(9, v);
    delay(20);
  }
  for (int v = 255; v > 0; v -= 5) {   // 51 шаг вниз
    analogWrite(9, v);
    delay(20);
  }
}
