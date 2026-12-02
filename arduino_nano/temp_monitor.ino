#include <LiquidCrystal.h>
#include <Adafruit_MLX90614.h>

Adafruit_MLX90614 mlx = Adafruit_MLX90614();

// Pin Definitions
const int triggerPin = 2; // Pin to receive trigger signal from Raspberry Pi
const int statusPin = 3;  // Pin to send status back to Raspberry Pi
const int buzzerPin = 4;  // Pin for buzzer
const int ledPin = 5;     // Pin for LED
const int rs = 7, en = 8, d4 = 9, d5 = 10, d6 = 11, d7 = 12; // 16x2 LCD pins

// Safe Body Temperature Thresholds (Celsius)
const float minTempThreshold = 20.0;
const float maxTempThreshold = 40.0;

LiquidCrystal lcd(rs, en, d4, d5, d6, d7);

void setup() {
  pinMode(triggerPin, INPUT);
  pinMode(statusPin, OUTPUT);
  pinMode(buzzerPin, OUTPUT);
  pinMode(ledPin, OUTPUT);

  digitalWrite(buzzerPin, LOW);
  digitalWrite(ledPin, LOW);
  digitalWrite(statusPin, LOW);

  mlx.begin();

  lcd.begin(16, 2);
  lcd.print("Temp Monitoring");
  delay(2000);
  lcd.clear();
}

void loop() {
  if (digitalRead(triggerPin) == HIGH) {
    float objectTemp = mlx.readObjectTempC();

    lcd.setCursor(0, 0);
    lcd.print("Temp: ");
    lcd.print(objectTemp);
    lcd.print(" C");

    if (objectTemp >= minTempThreshold && objectTemp <= maxTempThreshold) {
      lcd.setCursor(0, 1);
      lcd.print("Status: Safe");
      digitalWrite(buzzerPin, LOW);
      digitalWrite(ledPin, LOW);
      digitalWrite(statusPin, LOW); // Safe
    } else {
      lcd.setCursor(0, 1);
      lcd.print("Status: Danger!");
      digitalWrite(buzzerPin, HIGH);
      digitalWrite(ledPin, HIGH);
      digitalWrite(statusPin, HIGH); // Danger
    }

    delay(5000);
    lcd.clear();
  }
}
