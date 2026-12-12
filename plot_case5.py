"""Plot the Gaussian and lognormal delay densities of Case 5 (Fig. 5)."""
import math

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import lognorm, norm

MEAN, STD = 40.0, 8.0
s2 = math.log(1 + (STD / MEAN) ** 2)
s, mu = math.sqrt(s2), math.log(MEAN) - s2 / 2

x = np.linspace(10, 90, 400)
plt.figure(figsize=(6, 3.2))
plt.plot(x, norm.pdf(x, MEAN, STD), label="Gaussian (0.135% late)")
plt.plot(x, lognorm.pdf(x, s, scale=math.exp(mu)), "--", label="Lognormal (0.67% late)")
plt.axvline(64, color="k", lw=1)
plt.axvline(71, color="k", lw=1, ls=":")
plt.text(64, 0.051, "B = 64 ms", ha="right", fontsize=8)
plt.text(71, 0.051, " B = 71 ms", ha="left", fontsize=8)
plt.xlabel("One-way delay (ms)")
plt.ylabel("Density")
plt.legend(fontsize=8, loc="upper left")
plt.tight_layout()
plt.savefig("case5_densities.png", dpi=200)
print("saved case5_densities.png")
