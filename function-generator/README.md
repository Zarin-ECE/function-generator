# Analog Function Generator (Square · Triangle · Sine)

A breadboard function generator built from three LM741 op-amps, a diode wave shaper and a complementary transistor output buffer.

Course project for **ECE 2200, Electronics Circuits Design Laboratory**, Department of ECE, Khulna University of Engineering & Technology (KUET). Submitted 12 December 2024.

![Schematic](images/schematic.png)

## How it works

| Stage | Parts | Function |
|---|---|---|
| Square wave | U1, R1–R3, D1, D2 | Comparator with positive feedback, output clamped by back-to-back 4.7 V Zeners |
| Triangle wave | U2, R4, C1 | Integrator; R4 sets the frequency |
| Sine shaper | R5–R7, D3–D8 | Diodes progressively round off the triangle peaks |
| Gain and buffer | U3, R8, R9, Q1, Q2 | R9 sets the sine amplitude; Q1/Q2 increase output current |

Details and equations: [docs/theory.md](docs/theory.md)

## Measured results (from the project report)

| Waveform | Amplitude | Frequency |
|---|---|---|
| Square | 4.8 – 12 V | 1 – 11 kHz |
| Triangle | 4.8 – 12 V | 1 – 11 kHz |
| Sine | 4.8 – 12 V | 1 – 11 kHz |

The report does not say whether amplitudes are peak or peak-to-peak. See [Known issues](docs/known_issues.md) for how these compare with the schematic.

## Simulation

![Simulated waveforms](images/simulated_waveforms.png)

```bash
cd simulation
ngspice -b function_generator.cir
pip install numpy matplotlib
python plot.py
```

## Build it

1. Gather the parts in the [bill of materials](hardware/bom.csv).
2. Follow the [build and test guide](docs/build_guide.md).

**Power:** dual ±15 V DC supply.

## Repository layout

```
docs/        report, theory, build guide, known issues
hardware/    bill of materials
images/      schematic and simulation plot
simulation/  SPICE netlist and plotting script
```

## Limitations

- Limited frequency range.
- The sine wave has visible distortion.
- Square and triangle outputs are unbuffered and have no amplitude control in the schematic.

## Team

Md Faysal Khan, Israt Jahan Zarin, Ramisa Habib, Samiun Bari Chowdhury Sadat

**Supervisors:** Dr. A.B.M. Aowlad Hossain (Professor) and Mushfiqur Rahman Masuk (Lecturer), Dept. of ECE, KUET.

## License

MIT, see [LICENSE](LICENSE).
