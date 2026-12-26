#include <LiquidCrystal.h>
#include <DHT.h>

DHT dht(2, DHT11);
LiquidCrystal lcd(22, 23, 24, 25, 26, 27);

void setup() {
  Serial.begin(9600);
  dht.begin();

  lcd.begin(16, 2);
}

void loop() {
  float temp = dht.readTemperature();
  float humi = dht.readHumidity();

  Serial.print(temp);
  Serial.print(",");
  Serial.println(humi);
  
  lcd.setCursor(0, 0);
  lcd.print("Temp:");
  lcd.print(temp, 1);
  lcd.print(" C ");

  if (temp >= 20 && temp <= 24) {
    lcd.print(":)"); 
  } else { 
    lcd.print(":("); 
  }

  lcd.setCursor(0, 1);
  lcd.print("Humi:");
  lcd.print(humi, 1);
  lcd.print(" % ");

  if (humi >= 30 && humi <= 50) {
    lcd.print(":)"); 
  } else { 
    lcd.print(":("); 
  }

  delay (3000);
}