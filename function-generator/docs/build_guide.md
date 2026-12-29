# Build and test guide

Equipment: ±15 V dual supply, oscilloscope, multimeter, breadboard, jumper wires.

## Before powering up
- Check 741 pins: 2 (−), 3 (+), 4 (−15 V), 6 (output), 7 (+15 V).
- Check transistor pinouts in the datasheet for your exact parts; they vary by package and maker.
- D1 and D2 are in series with opposite orientations.
- Connect the supply midpoint to circuit ground.

## Build and test one stage at a time
1. **U1 and U2 together.** They form one loop and will not oscillate separately. Probe SQUARE and TRIANGLE.
2. **Sine shaper.** Probe the junction of R5 and R6.
3. **U3, Q1, Q2.** Probe SINE, then adjust R9 until the peaks are not clipped.
4. Turn R4 through its range and record frequency and amplitude.

## Troubleshooting
| Symptom | Check |
|---|---|
| No oscillation | Both supply rails, R1 feedback wire, C1, grounds |
| Output stuck near a rail | U1 inputs swapped, or a feedback connection open |
| Sine clipped | Reduce R9 |
| Transistors hot | Pinout, short circuit at the output |

The output has no current limiting, so do not short it.
