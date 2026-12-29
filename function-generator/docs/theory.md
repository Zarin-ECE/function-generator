# Theory of operation

## 1. Square and triangle loop
U1 and U2 form a closed loop. U1 switches when its + input crosses 0 V. U2 integrates U1's clamped output, and the resulting ramp is fed back through R1.

- Clamp level: Vsq = ±(Vz + Vf) ≈ ±(4.7 + 0.7) = ±5.4 V
- Ideal triangle peak: Vtri = Vsq × R1/R2 ≈ ±5.4 V
- Ideal frequency: f = R2 / (4 × R1 × R4 × C1) = 1 / (4 × R4 × C1), since R1 = R2

At R4 = 100 kΩ and C1 = 1 nF the ideal value is 2.5 kHz. Real 741 slew rate (about 0.5 V/µs) makes the frequency lower and the triangle larger than ideal, especially at high frequency.

## 2. Sine shaper
R5 and R6 attenuate the triangle. D3/D4 (through R7) start to soften the slope first, then the series pairs D5/D6 and D7/D8 limit the peaks.

## 3. Gain and output buffer
U3 is a non-inverting amplifier with feedback taken from the buffer output: gain = 1 + R9/R8, from 1 to 11. Q1 and Q2 are complementary emitter followers. Because they sit inside the feedback loop, U3 reduces their crossover distortion.
