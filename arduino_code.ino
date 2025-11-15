#include <Wire.h>

const int MPU = 0x68;
int16_t AccX, AccY, AccZ;

void setup() {
  Serial.begin(115200);
  Wire.begin();

  // Wake up MPU6050
  Wire.beginTransmission(MPU);
  Wire.write(0x6B);
  Wire.write(0);
  Wire.endTransmission(true);

  // Set accelerometer range ±2g
  Wire.beginTransmission(MPU);
  Wire.write(0x1C);
  Wire.write(0x00);
  Wire.endTransmission(true);

  Serial.println("Vibration Reading Start");
}

void loop() {
  // Read accelerometer registers
  Wire.beginTransmission(MPU);
  Wire.write(0x3B);  // AccX register
  Wire.endTransmission(false);
  Wire.requestFrom(MPU, 6, true);

  AccX = (Wire.read() << 8) | Wire.read();
  AccY = (Wire.read() << 8) | Wire.read();
  AccZ = (Wire.read() << 8) | Wire.read();

  // Print vibration data
  Serial.print(AccX); Serial.print(",");
  Serial.print(AccY); Serial.print(",");
  Serial.println(AccZ);

  delay(2); // 100 ms → 10 samples per second
}
