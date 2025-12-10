#include <Servo.h>

Servo latchServo;

const int servoPin = 4;
const int ledPin = 5;
const int buttonPin = 2;
const int trigPin = 9;
const int echoPin = 10;

bool isReleased = false;

void setup() {
  Serial.begin(115200);

  latchServo.attach(servoPin);
  pinMode(ledPin, OUTPUT);
  pinMode(buttonPin, INPUT_PULLUP);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);

  resetLatch();
}

void loop() {
  readUltrasonic();
  readButton();
  sendState();

  // Check for serial commands
  if (Serial.available()) {
    String cmd = Serial.readStringUntil('\n');

    if (cmd == "RELEASE") {
      releaseLatch();
    }
    else if (cmd == "RESET") {
      resetLatch();
    }
    else if (cmd.startsWith("LED:")) {
      int v = cmd.substring(4).toInt();
      digitalWrite(ledPin, v);
    }
  }

  delay(10);
}

void readUltrasonic() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  long duration = pulseIn(echoPin, HIGH);
  long distance = duration / 58;

  Serial.print("RANGE:");
  Serial.println(distance);
}

int lastButton = -1;
void readButton() {
  int b = digitalRead(buttonPin);
  if (b != lastButton) {
    lastButton = b;
    Serial.print("BUTTON:");
    Serial.println(b == LOW ? 1 : 0);
  }
}

void sendState() {
  Serial.print("LATCH:");
  Serial.println(isReleased ? 1 : 0);
}

void releaseLatch() {
  latchServo.write(90);
  isReleased = true;
}

void resetLatch() {
  latchServo.write(0);
  isReleased = false;
}
