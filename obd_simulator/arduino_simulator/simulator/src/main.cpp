#include <Arduino.h>


void setup() {
  Serial.begin(9600);
}

void loop() {
  int speed = random(0, 120);
  int rpm = speed * 40 + 800;
  int engineState = 1;
  int leftIndicator = random(0,2);
  int rightIndicator = random(0,2);
  int laneAssist = random(0,2);

  
  String msg = "{";
  msg += "\"speed\":" + String(speed) + ",";
  msg += "\"rpm\":" + String(rpm) + ",";
  msg += "\"engine\":" + String(engineState) + ",";
  msg += "\"left_indicator\":" + String(leftIndicator) + ",";
  msg += "\"right_indicator\":" + String(rightIndicator) + ",";
  msg += "\"lane_assist\":" + String(laneAssist);
  msg += "}\n";

  
  if(Serial.available()){
    String target = "123";
    String received = Serial.readStringUntil('\n');
    received.trim();
    if(received == target){
      Serial.println(msg);
    }

  }

 

  delay(100);
}
