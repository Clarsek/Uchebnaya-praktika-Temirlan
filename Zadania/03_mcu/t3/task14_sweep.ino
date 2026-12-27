#include <Servo.h>

Servo servo;

void setup() {
  servo.attach(9);
}

void loop() {
  for (int a = 0; a < 180; a++) {   // 180 шагов
    servo.write(a);
    delay(15);
  }
  for (int a = 180; a > 0; a--) {   // 180 шагов
    servo.write(a);
    delay(15);
  }
}
