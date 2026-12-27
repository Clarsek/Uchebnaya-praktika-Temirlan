#include <Servo.h>

Servo servo;

int pulse_for_angle(int angle) {
  return round(1000 + constrain(angle, 0, 180) * 1000.0 / 180);
}

void setup() {
  Serial.begin(9600);
  servo.attach(9);
  int angles[] = {0, 30, 45, 90, 135, 180};
  for (int angle : angles) {
    Serial.println(pulse_for_angle(angle));
    servo.writeMicroseconds(pulse_for_angle(angle));
    delay(500);
  }
}

void loop() {}
