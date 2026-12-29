# Known issues and open questions

## Report vs. schematic
- **Frequency:** ideal theory gives a minimum of 2.5 kHz with R4 = 100 kΩ, and the simulation about 1.9 kHz. The report measured 1 kHz. Check the actual values of R4 and C1.
- **Amplitude:** R9 changes only the sine output. The schematic has no control that would vary square or triangle from 4.8 V to 12 V.
- **Resistors:** the report's parts table omits the 1.8 kΩ resistor (R6).
- **Potentiometers:** the table lists one 10 kΩ, but the schematic also needs a 100 kΩ (R4).
- **3.15 kΩ:** not a standard value. Use 3.16 kΩ (1 %) or 3 kΩ + 150 Ω in series.

## Simulation results (simplified models)
| R4 | Frequency | Triangle (peak-to-peak) |
|---|---|---|
| 100 kΩ | 1.9 kHz | 12.7 V |
| 50 kΩ | 3.2 kHz | 14.8 V |
| 22 kΩ | 5.1 kHz | 19.8 V |
| 10 kΩ | 6.8 kHz | 26.3 V |

Sine output ranges from about 2.2 V peak-to-peak (R9 near 0) to 24.6 V (R9 = 10 kΩ).

These differ from the measured results. The op-amp, diode and transistor models are approximations.

The simulated sine also has a small step at each zero crossing. This is crossover distortion from the unbiased Q1/Q2 pair, which the slow 741 cannot fully correct.

## Possible improvements
- Replace the 741 with a faster op-amp such as TL081 or TL082.
- Add a small resistor in series with R4 so it cannot reach 0 Ω.
- Buffer the square and triangle outputs and give each an amplitude control.
- Bias Q1 and Q2 with two diodes to reduce crossover distortion.
- Add output current limiting.
- Design a PCB.
