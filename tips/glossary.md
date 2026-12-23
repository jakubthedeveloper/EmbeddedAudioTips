# Glossary

Words that come back on many pages, in alphabetical order. Each entry says what the word means in a box that makes sound, and most of them link to a page that shows it at work.

### Aux send

An extra output of a mixer, with its own level knob on every channel. It sends as much of each channel as you like to an effect, and the sound of the effect comes back on another channel. If that channel sends to the same aux again, the sound goes round in a circle and can get very loud. See [Can a DI box used backwards be a microphone input?](12-di-box-used-backwards.md)

### Block

A small packet of sound. The program doesn't handle samples one at a time, it collects a block, works on it and passes it on. My echo box uses blocks of 64 samples, about 1.5 milliseconds, and my drum synth 256, about 6 milliseconds. Each one has to be ready in time: [A millisecond and a half to make the next sound](27-audio-deadline.md). A job that repeats with every block can become a tone: [The hum that was my own code](01-hum-from-my-own-code.md).

### Buffer

A piece of memory where sound waits for its turn. A bigger buffer makes gaps less likely, but the sound comes out later: [How late is my echo?](35-how-late-is-my-echo.md) What a late sound does to a voice is in [Keep the voice analog, make only the echo digital](10-keep-the-voice-analog.md).

### Cache

A small, fast memory in the processor that keeps copies of what it read last from slower memory. If the next thing it needs is already there, it doesn't have to wait. See [Which memory for the echo, which for the reverb?](28-memory-for-echo-and-reverb.md)

### Capacitor

A part that lets changes through and blocks a steady voltage. The faster the change, the easier it gets through. That's why it can pass the music and stop a constant voltage, or lead fast noise away to ground. It can also take your high tones by accident: [The microphone hiding on my line input](14-microphone-on-my-line-input.md).

### Clipping

What happens when a signal wants to go higher than a circuit or a number allows. The tops are cut off flat, and you hear a harsh edge on the loudest notes. See [A clip light: comparator or code?](15-clip-light-comparator-or-code.md)

### Codec

The chip between the analog and the digital side. It turns sound into numbers (ADC, analog to digital converter) and numbers into sound (DAC, digital to analog converter). The codec on my audio boards is the ES8388.

### Compiler

The tool that turns the code a person can read into a program for the chip. It has settings, and one of them decides if the program should be small or fast. This can be the difference between a clean sound and gaps: [A millisecond and a half to make the next sound](27-audio-deadline.md).

### Core

One of the processors inside a chip. The ESP32 has two, so it can make the sound on one and read the knobs on the other at the same time: [Can reading the knobs make gaps in the sound?](29-two-cores.md)

### Datasheet

The document in which the maker of a part says what it does and what it can stand: the pins, the voltages, the limits. It describes the part alone and not your board, where the same pin can be connected to something else. See [This pin is already taken](26-pin-already-taken.md).

### dB

Decibel, a way to say how much stronger or weaker one signal is than another. 6 dB more is about twice the voltage, and 20 dB more is ten times. A minus means weaker.

### dBFS

Decibels below full scale, the level of digital sound. 0 dBFS is the largest number the system can hold, so real levels are below zero: −12 dBFS is quieter than −3 dBFS, and above 0 the sound is cut off. It says nothing about how loud the speaker plays, because that depends on everything after the numbers. I used it to find a lost 23 dB in [Where did my volume go?](09-where-did-my-volume-go.md)

### DI box

A small box from the stage. It takes the signal of an instrument and makes it fit the microphone input of a mixer, also over a long cable. A passive one has only a transformer inside and needs no power, so it works in the other direction too: [Can a DI box used backwards be a microphone input?](12-di-box-used-backwards.md)

### Diode

A part that lets current through in one direction only, and only after the voltage reaches a certain level, about 0.6 V for an ordinary silicon one. Two of them can cut off a voltage that is too high for an input: [How do I protect an input without spoiling the sound?](13-protecting-an-input.md)

### DMA

Direct memory access, a part of the chip that moves data without the program's help. In my boxes it carries the finished sound from memory to the codec. The program only has to put the next block there in time.

### Dry and wet

Dry is the sound as it is. Wet is only the effect, such as the echo or the reverb. What you hear from an effect box is usually a mix of both.

### ESP32

A small, cheap processor with Wi-Fi and Bluetooth, used in many homemade devices. On an audio board it sits next to a codec and a headphone socket.

### Feedback

Sending a part of the output back to the input. In an echo it makes the repeats: the more goes back, the longer they last, and when nothing is lost on the way, they never end. Between a microphone and a speaker it's the howl you know from the stage.

### Firmware

The program that lives inside a device and starts when you switch it on.

### Flash

The memory where the program is stored, also when the power is off. The ESP32 reads it through a cache, so code that isn't in the cache has to be fetched first, and that takes time.

### Float

A way to store numbers with a decimal point, usually in 32 bits. It holds very large and very small numbers, so a sound that is too loud for a moment isn't cut off yet. It still has to fit when it goes to the codec: [Many sounds, one output](31-many-sounds-one-output.md). What happens at the smallest numbers is in [When silence costs more than sound](34-when-silence-costs-more.md).

### Gain

How many times a circuit makes a signal bigger. The GAIN knob is usually at the start of the path and sets how strongly the sound goes in, and VOLUME is at the end. Too little gain leaves the music close to the noise, too much gives clipping.

### GPIO

A pin of the processor that the program can read or switch. The number in a name like GPIO22 is the one used in the code. It isn't the position of the pin on the board.

### Ground

The common zero of a device, the place from which all its voltages are measured. It should stand still, because when it moves, the music moves with it. See [One ground point, but not the metal box](07-one-ground-point-not-the-box.md).

### Ground loop

Two devices whose grounds are connected in two ways, for example through the audio cable and through the power supplies. The two ways form a ring, and the current that flows around it adds noise to the sound. See [A ground loop between my sampler and the mixer](06-ground-loop-with-the-mixer.md).

### I2C

A connection on two wires that many chips can share. It carries settings and readings, such as a volume or the position of a knob, and not the sound. See [Can my knobs share I2C wires with the audio chip?](22-knobs-on-their-own-bus.md)

### I2S

The connection that carries the sound itself, as numbers, between the processor and the codec. The name is close to I2C, but the two have different jobs.

### Impedance

How much a device holds back the current of a changing signal, such as sound. It's given in ohms. An input with a high impedance takes little current, so a weak source can feed it without losing level.

### IRAM

A small, fast memory inside the ESP32 for pieces of the program that must not wait for flash. See [A millisecond and a half to make the next sound](27-audio-deadline.md).

### Limiter

A part of the program, or a circuit, that turns the sound down for a moment when it would go over the ceiling. Clipping cuts the tops of the wave off, and a limiter makes the whole wave smaller, so it keeps its shape. See [Many sounds, one output](31-many-sounds-one-output.md).

### Line level

The strength of the signal that mixers, synthesizers and players send to each other, somewhere around a volt. A microphone gives far less, and a speaker output gives more.

### Mains

The electricity from the wall socket. It swings back and forth 50 times a second in Europe and 60 times in North America, so its hum has a pitch: [What is that hum?](02-what-is-that-hum.md) It can kill. These pages are about low-voltage boxes with a separate adapter, so there is no mains inside.

### MIDI

A way for instruments to tell each other what to play: which key was pressed and how hard. It carries no sound. See [How does a MIDI input work without a shared ground?](25-midi-in-without-a-shared-ground.md)

### Multimeter

A hand-held meter for voltage, resistance and connections. For most tests on these pages a cheap one is enough. The setting that beeps when its two probes are connected is called continuity, and you use it only with the power off.

### Op-amp

Operational amplifier, a ready-made amplifier in a chip. A few resistors around it decide if it makes a signal bigger, adds two signals together or only copies one. See [The little board between a microphone and an ESP32](11-board-between-microphone-and-esp32.md).

### Peak and RMS

Two ways to say how strong a signal is. The peak is its highest point, and it decides if the sound gets cut off. RMS is a kind of average, and it says more about how loud the sound seems. For a pure tone the RMS is 3 dB below the peak.

### Phantom power

48 V that a mixer can send up the microphone cable to microphones that need power. Switch it off before you connect a box of your own.

### Potentiometer

The part under a knob. It's a resistor with a contact that slides along it, so it can pass on any part of a voltage, from nothing to all of it. The program can read it as a position, or the sound can go straight through it: [Should the volume knob be analog?](16-analog-volume-knob.md)

### PSRAM

Extra memory in a separate chip next to the processor, larger and slower than the one inside. Not every ESP32 board has it. A long echo usually needs it: [Which memory for the echo, which for the reverb?](28-memory-for-echo-and-reverb.md)

### Pull-up

A resistor that gently holds a wire at the high voltage as long as nothing else pulls it down. Without it, a wire that isn't connected to anything gives random readings. See [How does my box know that no pedal is plugged in?](21-expression-pedal.md)

### Register

A numbered place inside a chip where one or a few of its settings live. The program changes a setting by writing a number there.

### Resistor

A part that limits the current. The more ohms it has, the less current gets through. "10 k" means 10,000 ohms.

### Sample

This word has two meanings. For a programmer it's one number, the height of the sound wave at one moment. For a musician it's a short recording that you play from a key or a pad. The sentence around it tells you which one it is.

### Sample rate

How many numbers describe one second of sound. My boxes use 44,100, the same as a CD.

### Semitone

The step from one key of a piano to the next one, black keys included. Twelve of them make an octave, which doubles the frequency. A hundredth of a semitone is called a cent.

### Serial port

The two wires, usually joined to the USB socket, over which the board and a computer send each other text. The *serial monitor* is the window on the computer that shows this text, for example in the Arduino program. Both sides have to use the same speed, often 115200 baud (bits per second). A letter that came in this way once silenced my echo: [One stray letter silenced my echo](39-one-stray-letter.md).

### Tip and sleeve

The contacts of an audio plug. The tip is its end and carries the sound. The sleeve is the long part next to the cable and carries the ground. A stereo plug has one more contact between them, the ring.

### Voltage divider

Two resistors in a row that pass on a fixed part of a voltage. A potentiometer does the same, and the knob chooses the part. How to calculate and check one is in [How do I protect an input without spoiling the sound?](13-protecting-an-input.md#check-a-divider-before-you-trust-it)

### WAV file

A sound file without compression: a short description at the start, then the samples one after another. It is large, but a program can read it and write it with little work. That's why samplers and test programs use it. You can make one yourself in [Listen before you flash](43-listen-before-you-flash.md).

## Questions or ideas?

If you have a question about a word on this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/glossary.md>
