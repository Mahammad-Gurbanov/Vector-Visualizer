from matplotlib import pyplot as plt
import numpy as np


plt.style.use("seaborn-v0_8-bright")
fig, ax = plt.subplots()
ax.set_title("Vector visualization")

ax.grid(visible=True, which="both")

plt.tight_layout()
plt.show()