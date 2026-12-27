const int LETTERS[3][3] = {{200, 200, 200}, {600, 600, 600}, {200, 200, 200}};

void setup() {
  pinMode(13, OUTPUT);
}

void loop() {
  for (int letter = 0; letter < 3; letter++) {
    for (int i = 0; i < 3; i++) {
      digitalWrite(13, HIGH);
      delay(LETTERS[letter][i]);
      digitalWrite(13, LOW);
      if (i < 2) delay(200);       // пауза между элементами
    }
    if (letter < 2) delay(600);    // пауза между буквами
  }
  delay(2000);                     // пауза перед повтором
}
