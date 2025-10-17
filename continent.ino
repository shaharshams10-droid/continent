// C++ code
//
void setup()
{
  for(int led=6; led<=13; led++)
    pinMode(led, OUTPUT);
  Serial.begin(9600);
}

void loop()
{
  if (Serial.available())
  {
    for(int led=6; led<=13; led++)
    	digitalWrite(led, 0);
    String input = Serial.readStringUntil('\n');
    input.trim();
    int con = input.toInt();
    digitalWrite(con+6, 1);
  }
}
//0=not found
//1=Asia
//2=Australia
//3=Europe
//4=Africa
//5=Antarctica
//6=North America
//7=South America