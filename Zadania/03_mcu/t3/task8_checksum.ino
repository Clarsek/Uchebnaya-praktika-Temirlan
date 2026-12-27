bool check(const String &text, byte expected) {
  byte sum = 0;
  for (unsigned int i = 0; i < text.length(); i++) sum += text[i];
  return sum == expected;
}

void setup() {
  Serial.begin(9600);
  String text = "T=24.8";
  byte sum = 0, x = 0;
  for (unsigned int i = 0; i < text.length(); i++) {
    sum += text[i];
    x ^= text[i];
  }
  Serial.print("SUM=");
  Serial.print(sum);
  Serial.print(" XOR=");
  Serial.println(x);
  Serial.println(check("T=24.8", 93) ? "OK" : "ERROR");
  Serial.println(check("T=24.9", 93) ? "OK" : "ERROR");
}

void loop() {}
