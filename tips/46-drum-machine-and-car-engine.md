# Can a car engine set the tempo of a drum machine?

> **In short:** An [ESP32](glossary.md#esp32) asks a parked car for its engine speed over Bluetooth, turns it into a tempo and sends [MIDI](glossary.md#midi) clock to a drum machine. The answers come too slowly for a steady clock, so asking and ticking are two separate jobs. I tested each end on its own first, and then the complete program led the drums in the parked car. Never use it while driving.

## The question

I have a car and a small drum machine, a Korg volca sample. When I push the gas pedal, the drums should speed up, and when I let it go, they should calm down with the engine.

The two have more in common than it seems. The car knows how many turns a minute its engine makes, and tells it to anybody who asks through the diagnostic socket, the one a mechanic uses. The drum machine can follow a tempo that comes from outside. In between I needed something that asks one and leads the other, and an ESP32, a small processor with Bluetooth, can do both.

![The car gives its engine speed to an adapter in the diagnostic socket, and the adapter sends it over Bluetooth to an ESP32. In the ESP32 there are two jobs. Job 1 asks for the engine speed and waits for the answer. Job 2 sends 24 MIDI ticks for every beat to the drum machine. Job 1 gives job 2 only two things, the tempo and whether to play or stop. Tested in the car with a small test program: from the car to job 1, 27.8 answers a second, no errors. Tested with the drum machine: a simpler clock without the glide, with a new random tempo every 2 seconds. The whole way at once worked in the parked car. Only with the car parked outdoors, and never while driving.](../images/engine_way_to_the_drums.svg)

The adapter is a plug with an ELM327 chip or a copy of it. It takes short lines of text over Bluetooth, asks the car and sends the answer back.

## What was going on

The drum machine doesn't get the tempo as a number. It gets *MIDI clock*, a row of ticks, 24 for every beat, and it plays as fast as the ticks come. At 120 BPM there is one every 20.8 ms. If they come unevenly, the groove stumbles.

The car can't keep up with that. In my recording an answer took 36 ms on average, longer than the time between two ticks. A program that asks, waits and then ticks would send some ticks late and others two at once:

![Three rows over 216 milliseconds, at 120 BPM. Row 1: the answers of the car come every 36 milliseconds. Row 2, one job for everything: a tick can go out only after an answer, so the ticks come at 0, 36, 72, 72, 108, 108, 144, 180, 180, 216 and 216 milliseconds, some alone and some two at once. Row 3, the clock has a job of its own: a tick comes every 20.8 milliseconds, always the same. The 36 milliseconds were measured in the car, the ticks are calculated.](../images/engine_ticks_and_answers.svg)

I didn't build that version, but you can [hear it on your computer](#1-hear-it-without-a-car-or-a-drum-machine).

## What I tried

I started with the two ends, each with a small program of its own.

**The car.** The first program only asked for the engine speed and printed it. I had expected 5 to 20 answers a second and got almost 28, and in the recording, almost 14 seconds long, not one was missing.

Before that, the first connection had failed with `UNABLE TO CONNECT`, because the program wanted an answer before the car's computer was ready to give one. The program now repeats its first question once a second until a real answer comes.

**The drum machine.** The second program knew nothing about cars. It sent the clock and picked a new random tempo between 60 and 180 BPM every two seconds. It worked with the volca sample, so the wires were right and the machine could follow.

## What I built from it

The complete program joins the two. One job asks the car and turns the engine speed into a tempo: 800 turns a minute is 56 BPM, 6,000 is 240, and everything between lies on a straight line. The other job only sends ticks. They share only two things: the wanted tempo, and whether the drums should play. If the car answers late, the clock goes on with the last one.

The ticks shouldn't jump to a new tempo either. With every tick the clock goes 15 % of the way to the new tempo, and never more than 6 BPM at once. It's the same idea as [a glide on a knob](32-knob-without-zipper-noise.md).

This is what the clock makes of my recording:

![Two charts over the same 13.7 seconds. Top, the engine speed recorded in the parked car: about 1,000 turns a minute at rest, a push on the gas pedal to 5,218 and back in about 4 seconds, a second push to 5,802, and then the engine stops and its speed falls to 0. Bottom, the tempo calculated from it: about 63 BPM at rest, 209 BPM at the first push, 229 at the second, and 56 BPM, the lowest tempo, when the engine stops. A dashed line shows the tempo without the glide. The blue line, with the glide, follows it a little later when the engine speeds up. Below 200 turns a minute the program sends MIDI Stop, at 12.7 seconds. The tempo is calculated with the rule and the glide of the program.](../images/engine_two_revs.svg)

The engine also starts and stops the drums. Above 500 turns a minute the program sends MIDI Start, and below 200 it sends Stop. The space between the two numbers keeps the drums from switching on and off when the engine is just at the limit. If no answer comes for two seconds, the program treats the engine as switched off.

Then I took the whole thing to the car. With every push on the gas the beat sped up, it calmed down together with the engine, and when I switched the engine off, the drums stopped too. You can see and hear it in [a film from the parked car](https://www.youtube.com/watch?v=1Vask22Z1ow), a bit over a minute long.

## Why this way

- I chose MIDI clock, although the volca sample also has a SYNC input, which takes two pulses for every beat. With 24 ticks the tempo can change in much smaller steps, and MIDI can also say Start and Stop.
- The car talks to the box over Bluetooth. Reading the car's own wires directly would probably be faster, but it needs one more chip and a connection to the car. The adapter only has to be plugged in.

The price is the delay. A push on the pedal has to wait for the next answer, and then for the glide. A jump from 60 to 180 BPM takes about 0.7 seconds (calculated).

## Check it on your bench

Steps 1 and 2 need no car. For step 1 a computer is enough.

### 1. Hear it without a car or a drum machine

This program has a made-up engine, somebody pushes its gas pedal twice, and the result is a sound file with a kick and a hi-hat. You need the GCC [compiler](glossary.md#compiler) (`g++`). On Windows you can get it with MSYS2, for example.

1. Save this as `tempo.h`. It holds the rule, the glide and the made-up engine:

   ```cpp
   #pragma once
   #include <math.h>

   // Engine speed (turns a minute) to tempo: 800 is 56 BPM, 6000 is 240.
   inline float rpmToBpm(float rpm) {
     float bpm = 56 + (rpm - 800) * (240 - 56) / (6000 - 800);
     return fmaxf(56, fminf(240, bpm));
   }

   // With every tick the tempo goes a part of the way to where it should be.
   struct Glide {
     float bpm = 56;
     double toNextTick(float target) {       // the answer is in microseconds
       float step = 0.15f * (target - bpm);
       bpm += fmaxf(-6, fminf(6, step));     // at most 6 BPM at once
       return 60000000.0 / (bpm * 24);       // 24 ticks in one beat
     }
   };

   // A made-up engine: quick to speed up, slower to calm down.
   struct ToyEngine {
     float rpm = 900;
     void run(bool gas, float seconds) {
       float target = gas ? 5500 : 900;
       float slowness = gas ? 0.6f : 1.3f;
       rpm += (target - rpm) * (1 - expf(-seconds / slowness));
     }
   };
   ```

2. Save this next to it as `listen.cpp`:

   ```cpp
   #include <cstdint>
   #include <cstdio>
   #include <cstdlib>
   #include <vector>
   #include "tempo.h"

   const bool ONE_JOB = false;        // true: the clock waits for the car
   const int RATE = 44100;            // numbers for one second of sound
   const int SECONDS = 16;
   const double ANSWER = 36000;       // the car's answer takes 36 ms

   std::vector<float> sound(SECONDS * RATE);

   void hit(double us, bool kick) {
     size_t start = us * RATE / 1000000;
     for (int i = 0; i < RATE / 8; i++) {
       float t = (float)i / RATE, wave;
       if (kick) wave = 0.18f * sinf(6.2832f * (55 * t + 4 * (1 - expf(-t * 40)))) * expf(-t * 25);
       else wave = 0.05f * (rand() % 2001 / 1000.0f - 1) * expf(-t * 150);
       if (start + i < sound.size()) sound[start + i] += wave;
     }
   }

   bool saveWav(const char *name) {   // 16 bits, one channel
     FILE *f = fopen(name, "wb");
     if (!f) return false;
     auto number = [f](uint32_t n, int bytes) {
       for (int i = 0; i < bytes; i++) fputc(n >> (8 * i) & 255, f);
     };
     uint32_t size = sound.size() * 2;
     fputs("RIFF", f);     number(36 + size, 4);
     fputs("WAVEfmt ", f); number(16, 4);
     number(1, 2);         number(1, 2);
     number(RATE, 4);      number(RATE * 2, 4);
     number(2, 2);         number(16, 2);
     fputs("data", f);     number(size, 4);
     for (float x : sound) number((uint32_t)lround(fmaxf(-0.25f, fminf(0.25f, x)) * 32767), 2);
     return fclose(f) == 0;
   }

   int main() {
     ToyEngine engine;
     Glide glide;
     double nextTick = 0, nextAnswer = 0;
     for (int tick = 0; nextTick < SECONDS * 1e6; tick++) {
       for (; nextAnswer <= nextTick; nextAnswer += ANSWER) {
         double s = nextAnswer / 1e6;
         engine.run((s > 4 && s < 6) || (s > 10 && s < 10.6), ANSWER / 1e6);
       }
       // In one job, a tick can go out only after the car has answered.
       double sent = ONE_JOB ? ceil(nextTick / ANSWER) * ANSWER : nextTick;
       if (tick % 24 == 0) hit(sent, true);      // a kick on every beat
       if (tick % 6 == 0) hit(sent, false);      // a hi-hat four times a beat
       if (tick % 48 == 0)
         printf("%5.1f s  %4.0f turns a minute  %3.0f BPM\n", sent / 1e6, engine.rpm, glide.bpm);
       nextTick += glide.toNextTick(rpmToBpm(engine.rpm));
     }
     if (!saveWav("engine.wav")) return 1;
     printf("saved engine.wav\n");
   }
   ```

3. Build it and run it:

   ```
   g++ -O2 listen.cpp -o listen
   ./listen
   ```

   It prints the engine speed and the tempo every two beats, and at the end `saved engine.wav`.

4. **Turn the volume of the computer down**, play `engine.wav` and bring the volume up slowly. The drums start at about 60 BPM, race up to about 210, calm down, and do it once more, but not as far.

5. Change `ONE_JOB` to `true`, build, run and listen again. Now the clock waits for the car. While the engine calms down, the hi-hat should hang at one speed and then stumble into the next, because the time between two hits can only be 72 ms, 108 ms and so on, in steps of 36. At rest you hear no difference: the hits are 252 ms apart there, which happens to be seven times 36.

Then try your own rule in `rpmToBpm`, or change `0.15f` to `0.02f` for a very lazy drummer.

### 2. Play a drum machine with a made-up engine

Here the BOOT button of an ESP32 board is the gas pedal. Take a board with the classic ESP32, not an S3 or C3, and not an audio board, because there [these pins can already have another job](26-pin-already-taken.md). You also need a drum machine with a round MIDI IN socket, two 47 Ω resistors, a five-pin DIN socket and a MIDI cable.

![Three wires from an ESP32 to a five-pin DIN socket, drawn from the solder side with the notch on top. From there the pins are, from left to right, 1, 4, 2, 5, 3. The 3.3 volt pin goes through 47 ohms to DIN pin 4. GPIO25 goes through 47 ohms to DIN pin 5. Ground goes to DIN pin 2. Pins 1 and 3 stay free. From the front the socket is a mirror image: 3, 5, 2, 4, 1. Use the 3.3 volt pin, never 5 volts, and connect the wires with USB unplugged. This circuit worked with a volca sample.](../images/engine_midi_out_wires.svg)

1. Load the [program for the ESP32](#a-made-up-engine-on-the-esp32) into the board and unplug USB.
2. Connect the wires as in the drawing, with [GPIO25](glossary.md#gpio) as the output. If your socket has its legs at the bottom, find each one with the beep of a meter, starting from the holes in the front. Check twice that DIN pin 4 gets 3.3 V and not 5 V, because the 5 V could reach GPIO25 through the drum machine, and a pin of the ESP32 takes 3.6 V at most.
3. Turn the volume of the drum machine all the way down. Connect the MIDI cable from your socket to its MIDI IN, choose a pattern and set the machine to follow an external clock, if it has such a setting.
4. Plug in USB without touching BOOT, because a board that starts with BOOT pressed waits for a new program.
5. Bring the volume up slowly. The pattern should play at about 60 BPM. If it doesn't start by itself, press play.
6. Hold BOOT for two seconds. The tempo should climb to a bit over 200 BPM and fall back in a few seconds when you let go.

If nothing moves, look at the [serial monitor](glossary.md#serial-port) at 115200. If the tempo changes there but not in the drums, check the clock setting of the machine, and then if DIN pins 4 and 5 are swapped.

### 3. Ask a real engine

This step only reads the engine speed on a laptop. **Before you start:**

- **Park outdoors, away from open windows and not on dry grass, because the exhaust gets hot. Never do this in a garage, even with the door open.** Exhaust gas contains carbon monoxide, which has no smell and can kill.
- **Pull the handbrake and put the gearbox in neutral, or in P.** One person sits in the driver's seat and does only the pedal. Another one, on the passenger side, has the laptop.
- **Keep the driver's feet free.** The diagnostic socket is usually under the dashboard, close to the pedals. Nothing may hang there: no cables, no ESP32, no adapter on an extension cord.
- **Never use it while driving, not even from the passenger seat.** Unplug the ESP32 and take the adapter out before you drive away.
- **Only read.** The program sends two questions to the car, `0100` (what can you tell me?) and `010C` (how fast is the engine?). Don't try other numbers to see what happens. `04`, for example, erases the stored fault codes.

The adapter has to use Bluetooth Classic, not only Bluetooth LE. That's also why the board has to be a classic ESP32: the S3 and the C3 don't have it.

1. Plug in the adapter with the ignition off. Then switch the ignition on, connect an Android phone to the adapter and check with any app for such adapters that it shows the engine speed. Write down the Bluetooth name of the adapter and its PIN.
2. Switch Bluetooth off on the phone. The adapter talks to one device at a time.
3. Put the name and the PIN into [the program that asks the car](#asking-the-car). If your car is older than about 2002, also put `delay(100);` at the end of `loop()`, because the manual of the ELM327 warns that some older cars can't take questions this fast. Then load the program and open the serial monitor. With the ignition on and the engine off you should see `0 turns a minute`. Everything up to here works with the engine off.
4. Start the engine and let it warm up. You should see its speed at rest, about 1,000 in my car. Now push the gas gently and let it go. You don't need to go as high as my recording: 3,000 turns a minute already make 134 BPM.
5. Switch the engine and the ignition off, and take the adapter out, so that it doesn't drain the battery.

To join steps 2 and 3, the answer of the car goes where the made-up engine is now. My complete program does that. All the rules above still apply: parked outdoors, one person only for the pedal. Start with the volume down, and keep the ESP32 and the drum machine on the passenger side.

## Going deeper

### A made-up engine on the ESP32

It uses the same `tempo.h` as step 1. In the Arduino program put it next to the sketch, in PlatformIO into `src/`. The program was compiled with Arduino-ESP32 3.3.9, and the clock was tried on a computer with a replaced timer, but it was not run on a board:

```cpp
#include <Arduino.h>
#include <atomic>
#include "tempo.h"

const int MIDI_TX = 25;
const int GAS = 0;                  // the BOOT button
std::atomic<float> target{56};      // the one number that both jobs share

void clockJob(void *) {
  Glide glide;
  double next = esp_timer_get_time();
  Serial2.write(0xFA);              // MIDI Start
  for (;;) {
    double wait = next - esp_timer_get_time();
    if (wait > 1500) { vTaskDelay(1); continue; }   // let others work
    if (wait > 0) continue;
    if (wait < -100000) next = esp_timer_get_time();  // far too late: start afresh
    Serial2.write(0xF8);            // one tick
    next += glide.toNextTick(target);   // counted from the plan, not from now
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(GAS, INPUT_PULLUP);
  Serial2.begin(31250, SERIAL_8N1, -1, MIDI_TX);
  // Priority 3, so the clock can interrupt loop(), which has 1.
  xTaskCreatePinnedToCore(clockJob, "clock", 4096, nullptr, 3, nullptr, 1);
}

void loop() {
  static ToyEngine engine;
  static int count = 0;
  delay(36);                        // as long as the car's answer takes
  engine.run(digitalRead(GAS) == LOW, 0.036f);
  target = rpmToBpm(engine.rpm);
  if (++count % 14 == 0)
    Serial.printf("%4.0f turns a minute -> %3.0f BPM\n", engine.rpm, target.load());
}
```

`next` grows from the plan and not from the moment the tick really went out, so a late tick doesn't push all the later ones back. Both jobs can stay on one core, because they don't have much to do. [Can reading the knobs make gaps in the sound?](29-two-cores.md) is about a job that needs a core for itself.

### Asking the car

This is a short version of my test program. It needs Arduino-ESP32 3.x and was compiled with 3.3.9, in PlatformIO with platform 55.03.39 from pioarduino. It was tried on a computer with a made-up adapter, but not on a board or in a car.

The compiler warns that `BluetoothSerial` is going away. In 4.0 its functions have changed, so this program won't build there as it is.

```cpp
#include <Arduino.h>
#include <BluetoothSerial.h>

const char *ADAPTER = "the name your phone shows";
const char *PIN = "1234";           // often 1234 or 0000
BluetoothSerial bt;

// Sends one line and returns the answer, up to the ">" at its end.
String ask(const char *line, uint32_t limit = 2000) {
  while (bt.available()) bt.read();
  bt.print(line);
  bt.print('\r');
  String answer;
  uint32_t start = millis();
  while (millis() - start < limit) {
    if (!bt.available()) { delay(1); continue; }
    char c = bt.read();
    if (c == '>') return answer;
    if (c > ' ') answer += c;       // no spaces, no line ends
  }
  return "";
}

float engineSpeed() {               // turns a minute, -1 for no answer
  String a = ask("010C1");
  int at = a.indexOf("410C");
  if (at < 0 || (int)a.length() < at + 8) return -1;
  return strtol(a.substring(at + 4, at + 8).c_str(), nullptr, 16) / 4.0f;
}

void setup() {
  Serial.begin(115200);
  bt.begin("ESP32", true);          // true: this side makes the call
  bt.setPin(PIN, strlen(PIN));
  Serial.println("connecting, up to 30 seconds");
  if (!bt.connect(ADAPTER)) {
    Serial.println("no adapter found, press reset to try again");
    while (true) delay(1000);
  }
  // Settings of the adapter, not of the car.
  for (const char *s : {"ATZ", "ATE0", "ATL0", "ATS0", "ATH0", "ATSP0"}) ask(s, 4000);
  while (ask("0100", 12000).indexOf("4100") < 0) {
    Serial.println("the car doesn't answer yet");
    delay(1000);
  }
}

void loop() {
  float rpm = engineSpeed();
  if (rpm < 0) Serial.println("no answer");
  else Serial.printf("%.0f turns a minute\n", rpm);
}
```

**The question.** `01` means "show me current data" and `0C` is the engine speed. The `1` at the end tells the adapter to expect one answer, so it doesn't wait to see if more are coming. The lines that begin with `AT` are for the adapter and don't reach the car.

**The answer.** The car repeats the question with 40 added to the first number, and then sends two bytes. They count quarters of a turn:

```text
41 0C 0F A0  ->  0FA0 is 4000  ->  4000 / 4 = 1000 turns a minute
```

**The current in the MIDI cable.** With 1.4 V on the LED in the drum machine and 220 Ω in front of it (calculated, typical values):

```text
(3.3 - 1.4) / (47 + 47 + 220) = 6.1 mA
```

MIDI needs about 5 mA. I took 47 Ω because I had it. The MIDI specification gives 33 Ω and 10 Ω for 3.3 V. What happens at the other end of the cable is in [How does a MIDI input work without a shared ground?](25-midi-in-without-a-shared-ground.md)

## Where this comes from

- [I Turned My Car Into a Drum Machine Tempo Controller](https://www.youtube.com/watch?v=1Vask22Z1ow), my film of the complete program at work
- My car tempo project, which isn't public: the two test programs, the complete one, the notes and the recording from the car
- [ELM327 datasheet](https://cdn.sparkfun.com/assets/learn_tutorials/8/3/ELM327DS.pdf), the questions, the extra `1` and the warning about older cars
- [OBD-II PIDs](https://en.wikipedia.org/wiki/OBD-II_PIDs) on Wikipedia, the list of questions and how to read the answers
- [MIDI 1.0 Electrical Specification Update (CA-033)](https://midi.org/5-pin-din-electrical-specs), the output circuit for 3.3 V

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If something stranger than a metronome sets your tempo now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/46-drum-machine-and-car-engine.md>
