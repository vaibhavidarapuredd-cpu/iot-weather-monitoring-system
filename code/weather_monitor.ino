
#define BLYNK_TEMPLATE_ID "YOUR_TEMPLATE_ID"
#define BLYNK_TEMPLATE_NAME "Weather Monitoring"
#define BLYNK_AUTH_TOKEN "YOUR_AUTH_TOKEN"

#include <ESP8266WiFi.h>
#include <BlynkSimpleEsp8266.h>
#include <Wire.h>
#include <Adafruit_BMP085.h>
#include <DHT.h>

char ssid[] = "YOUR_WIFI_NAME";
char pass[] = "YOUR_WIFI_PASSWORD";

#define DHTPIN D4
#define DHTTYPE DHT11

#define LDR_PIN D5
#define RAIN_PIN D6

DHT dht(DHTPIN, DHTTYPE);
Adafruit_BMP085 bmp;
BlynkTimer timer;

void sendSensorData() {

  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();

  if (isnan(temperature) || isnan(humidity)) {
    Serial.println("DHT11 reading failed!");
    return;
  }

  Serial.print("Temperature: ");
  Serial.println(temperature);

  Serial.print("Humidity: ");
  Serial.println(humidity);

  Blynk.virtualWrite(V0, temperature);
  Blynk.virtualWrite(V1, humidity);

  float pressure = bmp.readPressure() / 100.0;

  Serial.print("Pressure: ");
  Serial.println(pressure);

  Blynk.virtualWrite(V2, pressure);

  int lightStatus = digitalRead(LDR_PIN);
  int rainStatus = digitalRead(RAIN_PIN);

  Blynk.virtualWrite(V3, lightStatus);
  Blynk.virtualWrite(V4, rainStatus);

  Serial.println("-------------------");
}

void setup() {

  Serial.begin(115200);

  dht.begin();
  Wire.begin(D2, D1);

  pinMode(LDR_PIN, INPUT);
  pinMode(RAIN_PIN, INPUT);

  if (!bmp.begin()) {
    Serial.println("BMP180 not detected!");
  }

  Blynk.begin(
    BLYNK_AUTH_TOKEN,
    ssid,
    pass
  );

  timer.setInterval(3000L, sendSensorData);
}

void loop() {

  Blynk.run();
  timer.run();

}
