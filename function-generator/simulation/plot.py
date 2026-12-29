"""Plot the output of function_generator.cir. Run from this folder:
   ngspice -b function_generator.cir && python plot.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

d = np.loadtxt("waves.txt")           # columns: t, sq, t, tri, t, sine
t = d[:, 0]
keep = t >= t[-1] - 1.5e-3
fig, axes = plt.subplots(3, 1, figsize=(9, 7), sharex=True)
for ax, col, name in zip(axes, (1, 3, 5), ("Square", "Triangle", "Sine")):
    ax.plot((t[keep] - t[keep][0]) * 1e3, d[keep, col])
    ax.set_ylabel(f"{name} (V)")
    ax.grid(alpha=0.3)
axes[0].set_title("SPICE simulation, R4 = 50 kΩ, R9 = 5 kΩ (simplified models)")
axes[-1].set_xlabel("Time (ms)")
fig.tight_layout()
fig.savefig("../images/simulated_waveforms.png", dpi=130)
