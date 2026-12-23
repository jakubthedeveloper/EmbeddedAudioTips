# A screen that does not flicker

> **In short:** If a program clears the whole screen before each new picture, the picture is gone for a moment every time, and you see that as flicker. My oscilloscope goes across the screen one column at a time instead, erases the old wave there and draws the new one at once. Each spot is then dark for well under a millisecond, and not for up to a tenth of a second (calculated).

## The question

I have a [small oscilloscope](https://github.com/jakubthedeveloper/ESP32-oscilloscope), a screen that shows sound as a moving wave. An ESP32 (a small processor board) listens to the music and draws the wave on a color screen, up to 25 times a second. Behind the wave there is a grid that never moves.

The first idea for a moving picture is simple: clear the screen, draw the grid, draw the wave, repeat. Why does this flicker, and what can you do instead?

## What was going on

The screen is made of dots, 480 across and 320 down on mine. It has its own memory with the color of every dot, and it shows whatever is in that memory. The processor changes the dots by sending new colors over a few wires, one after another.

The screen doesn't know when a picture is finished. It shows the half-made ones too, and clearing is also a picture: a black one. On my screen the clearing alone takes 92 ms, almost a tenth of a second (calculated), because every dot has to be sent even if it was black already.

![Eight small screens with a grid and a wave. Upper row, clear everything and draw again, 113 ms: the old picture at 0 ms, the upper half black at 46 ms, only the grid and no wave at 98 ms, half of the new wave at 106 ms. Lower row, column by column, 20 ms: the old picture at 0 ms, then the new wave on the left and the old wave on the right of a line that moves to the right, at 7 and 13 ms, and the new picture at 20 ms. In the lower row there is a wave on the screen all the time. The new wave is shifted here so that you can tell it from the old one. Calculated for a loud 110 Hz tone, counting only the data.](../images/screen_caught_half_way.svg)

## What I tried

My first version already left most of the screen alone. It erased only the old wave, but in all 480 columns first. Then it drew the grid again, and the new wave last.

That sends much less, but the wave is still missing for a while in every picture. The middle strip below shows a simpler form of this order, calculated with the line I draw today: only the grid under the old wave is repaired, not the whole grid. What matters for flicker is how long a spot stays dark between erasing and drawing:

![Three time strips of 240 ms for one spot of a wave that stands still. Clear the whole screen, then draw: dark for 89 ms, every 113 ms. Erase the whole wave, then draw: dark for 11 ms, every 40 ms. Erase and draw column by column: dark for 0.03 ms, every 40 ms, drawn as thin lines that are wider than the real gap. Calculated for a loud 110 Hz tone, counting only the data. The second and the third order send the same data.](../images/screen_spot_goes_dark.svg)

The second and the third strip send the same data and take the same time. Only the order is different. These are times in the screen's memory. The screen reads this memory again and again, so the shorter the gap, the smaller the chance that you see it.

## What I changed

The program now finishes one column before it goes to the next:

![Four close-ups of the same 13 by 21 dots with one column marked. 1: the columns on the left already have the new line, the marked one and those on the right have the old line. 2: in the marked column the piece with the old line is black, and there is a gap in the grid. 3: the dot of the grid that was under the old line is back. 4: the new line is drawn in this column and joined to the one before it. Then the next column, 480 times. On the real screen both lines have the same color. The darker dots are the dim edge of the line. Drawn with the rules of the program for an example wave.](../images/screen_one_column.svg)

To erase the old line, the program has to know where it was. So it keeps a small table with the height of the last wave in every column. It doesn't check if the wave has changed. It redraws the wave in all columns every time and leaves the rest of the screen alone.

With 50 ms of sound across the screen and a thinner line than today's, the program counted 25.0 pictures a second, which is the limit I set.

## Why this way

You can also build the whole picture in the processor's memory and then send it over the old one. The screen never gets an empty picture, so nothing goes dark between two pictures either. Samplotron, my sampler, works this way. Its screen is small and has one color, so a whole picture takes only 1 KB.

A color picture for the oscilloscope would take about 300 KB. The ESP32 has 520 KB for everything, and the sound in my oscilloscope already takes about 146 KB (calculated). Sending a whole picture would also be slow: at most about 11 of them a second.

So for a small screen with one color I would build the picture in memory. For a large color screen where only a line moves, I would go column by column.

## What it costs

The speed depends on the sound. The more the wave goes up and down, the more dots there are to erase and draw, so a loud, high tone gets fewer pictures a second. Each column is still finished at once, so no spot stays dark for long.

![Pairs of bars with the time for one picture, clearing the whole screen first and then column by column. Silence: 106 and 13 ms. 110 Hz: 113 and 20 ms. 440 Hz: 124 and 36 ms. 1000 Hz: 142 and 63 ms. A line marks 40 ms, the most for 25 pictures a second. Clearing the whole screen is always above it. Column by column is above it only for 1000 Hz. Calculated for loud tones and a window of 20 ms, counting only the data. The program's own work comes on top.](../images/screen_time_per_picture.svg)

The program also has more to take care of:

- Erasing the line makes a hole in the grid, so the program has to know where the grid was. With a photo in the background this would be much harder.
- Anything that stands over the wave, like the number that shows up in the corner of my screen for a moment, has to be drawn again after every wave.
- For a moment there are two waves, the new one on the left and the old one on the right, as in the first diagram, where the wave has moved a lot. If it has moved only a little, you may see a small step between them. This is called *tearing*, and going column by column doesn't remove it.

## Check it on your bench

This test shows the same wave in three ways, five seconds each. **The third way makes the screen blink, about 10 times a second on a screen like mine and up to 25 times on a small one. Don't run it if you, or anyone who can see the screen, is sensitive to flashing light.** It comes last, after ten seconds, and then the test starts again.

You need a color screen that already works with the TFT_eSPI library, up to 480 dots wide. If yours is new, first set its chip and pins in the library's `User_Setup.h` and run the example `TFT_graphicstest_one_lib` until you see a picture.

This program compiles for the ESP32, and its drawing was checked on a computer, but not on a real screen.

```cpp
// Warning: this program makes the screen blink, up to 25 times a second.
#include <TFT_eSPI.h>

const bool MOVE = false;       // true: the wave runs sideways
TFT_eSPI tft;
int W, H, oldY[480], newY[480];

void clearScreen() {
  tft.fillScreen(TFT_BLACK);
  tft.drawFastHLine(0, H / 2, W, TFT_DARKGREY);
}

void eraseColumn(int x) {      // the old line, and one dot more on each side
  int a = oldY[max(x - 1, 0)], b = oldY[x], c = oldY[min(x + 1, W - 1)];
  int top = min(a, min(b, c)) - 2, bottom = max(a, max(b, c)) + 2;
  tft.drawFastVLine(x, top, bottom - top + 1, TFT_BLACK);
  if (top <= H / 2 && bottom >= H / 2) tft.drawPixel(x, H / 2, TFT_DARKGREY);
}

void drawColumn(int x) {       // three dots thick, joined to the column before
  for (int d = -1; d <= 1 && x > 0; d++)
    tft.drawLine(x - 1, newY[x - 1] + d, x, newY[x] + d, TFT_WHITE);
}

void setup() {
  Serial.begin(115200);
  tft.init();
  tft.setRotation(1);
  W = min((int)tft.width(), 480);
  H = tft.height();
  clearScreen();
}

void loop() {
  static float shift = 0;
  static int lastWay = 0;
  int way = millis() / 5000 % 3 + 1;         // a new way every 5 seconds
  if (MOVE) shift += 0.1;
  for (int x = 0; x < W; x++) newY[x] = H / 2 + H / 3 * sin(shift + 12.6 * x / W);

  unsigned long start = micros();
  if (way == 3) clearScreen();               // 3. clear the whole screen
  if (way == 2) for (int x = 0; x < W; x++) eraseColumn(x);  // 2. the whole wave
  for (int x = 0; x < W; x++) {
    if (way == 1) eraseColumn(x);            // 1. one column at a time
    drawColumn(x);
  }
  unsigned long time = micros() - start;
  if (way != lastWay) Serial.printf("way %d: %lu us\n", way, time);
  lastWay = way;
  memcpy(oldY, newY, sizeof(oldY));
  while (micros() - start < 40000) delay(1);  // at most 25 pictures a second
}
```

1. Open the [serial monitor](glossary.md#serial-port) at 115200. It prints the number of the way each time it changes, and the time for one picture in microseconds.
2. Start with `MOVE = false`. The wave stands still, so everything that blinks is flicker and not movement.
3. Watch the three ways. In the first, column by column, the picture should stand still. In the second only the wave goes dark, so it can look weaker or tremble. In the third the whole picture should blink.
4. If the picture blinks in the first way too, the drawing is probably not the reason. Check the backlight (the lamp behind the screen) and its supply.
5. Compare the times, but skip the very first line, because at the start there is no old wave to erase. The first and the second way should take about the same time, although they can look different.
6. Change to `MOVE = true`, upload the program again and watch the first way. Dots that stay behind mean that too little is erased. A small step in the wave is tearing.

If your own wave jumps sideways from picture to picture, that is not flicker. Start every picture at the same place of the wave, for example where it crosses the middle on its way up. My oscilloscope looks for such a place in each new piece of sound.

## Going deeper

**How long does your screen take?** Multiply the dots by the bits for each dot and divide by the clock of the link:

`480 * 320 * 24 / 40,000,000 = 0.092 s`

My screen has an ILI9488 chip on SPI (a fast link with a few wires), and the library sends it 3 bytes, or 24 bits, for each dot. Many other color screens take 16 bits. This is the least it can take, because the program's own work comes on top.

**Small pieces are not free.** Before each piece the library says where it goes, and that takes 11 bytes, as much as almost four dots. For the 110 Hz tone the program sends about 101,000 bytes in 20 ms, and more than half of them are such addresses. That's why the program sends between 5 and 6 times less than with clearing, although the columns have about 12 times fewer dots.

**The main loop** of the drawing, from the oscilloscope:

```cpp
for (int16_t x = 0; x < width_; ++x) {
  if (hasDisplayedWaveform_) {
    eraseDisplayedColumn(x);
  }
  drawLatestColumn(x);
}
```

**What exactly to erase.** The line is joined from column to column, so on a steep wave it covers a long piece of a column, and this piece can come from either side. The program looks at the old heights in three columns, the one before, this one and the next. It erases from the highest to the lowest of them, and 3 dots more on each side. The line reaches only 2 dots from its middle.

**The memory for the last wave** is 1,920 bytes: 480 columns, two heights for each, 2 bytes per height.

**The screen can be heard too.** In my sampler its noise got into the sound. That story is in [One ground point, but not the metal box](07-one-ground-point-not-the-box.md).

## Where this comes from

- [ESP32 Oscilloscope](https://github.com/jakubthedeveloper/ESP32-oscilloscope): [`OscilloscopeVisualization.cpp`](https://github.com/jakubthedeveloper/ESP32-oscilloscope/blob/main/src/visualizations/OscilloscopeVisualization.cpp), the drawing. `eraseDisplayedColumn()` erases one column and `drawLatestColumn()` draws it.
- Samplotron: [`display_ssd1309.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/display_ssd1309.cpp), the picture built in memory. `clearBuffer()` clears the memory and not the screen, and `sendBuffer()` sends the finished picture.
- [TFT_eSPI](https://github.com/Bodmer/TFT_eSPI), the library that sends the dots. The calculations count what version 2.5.43 sends.

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If the picture on your screen stands still now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/23-screen-without-flicker.md>
