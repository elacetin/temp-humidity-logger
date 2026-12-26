# Temperature and Humidity Logger

Measures room temperature and humidity with an Arduino, shows the readings on an LCD, and logs and graphs them live in Python.

## Parts

- Arduino board: TODO (e.g. Mega 2560)
- DHT11 temperature and humidity sensor
- 16x2 LCD
- Breadboard and jumper wires

## Wiring

| Component | Arduino pin |
|---|---|
| DHT11 data | 2 |
| LCD RS | 22 |
| LCD E | 23 |
| LCD D4 | 24 |
| LCD D5 | 25 |
| LCD D6 | 26 |
| LCD D7 | 27 |

![Wiring diagram](wiring.png)

[Try the simulation on Wokwi](https://wokwi.com/projects/484500452149865473). It uses a DHT22, since Wokwi doesn't have a DHT11.

## How it works

1. The Arduino reads the DHT11 every 30 seconds.
2. The LCD shows both values, with a `:)` when they are in a comfortable range (20-24 °C, 30-50% humidity) and a `:(` when they are not.
3. The Arduino sends each reading to the computer over USB serial as `temperature,humidity`.
4. The Python script skips failed readings, saves the rest to `readings.csv` with a timestamp, and updates the live graph.

## Experiment

I recorded a baseline, then changed one thing in the room at a time.

| Time | Change |
|---|---|
| TODO | Baseline, no changes |
| TODO | TODO |

**My prediction:** TODO

**What happened:** TODO

## How to run it

1. Install the DHT sensor library in the Arduino IDE and upload the sketch.
2. Install the Python libraries:

   ```
   python3 -m pip install pyserial matplotlib
   ```

3. In `temp_graph.py`, change the serial port to match your Arduino.
4. Close the Arduino Serial Monitor, then run:

   ```
   python3 temp_graph.py
   ```

Close the graph window to stop logging.

## Limitations

The DHT11 is a low-precision sensor (about ±2 °C), so small temperature changes may not show up clearly.

## What I learned

- TODO: a problem I hit and how I fixed it
- TODO: what I would improve next