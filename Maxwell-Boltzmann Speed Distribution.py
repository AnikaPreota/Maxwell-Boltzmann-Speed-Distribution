import numpy as np
import matplotlib.pyplot as plt
import math

R = 8.31  # universal (molar) gas constant (R) J/mol*K
# T = np.array([10, 300, 1000])  # Temperature (K)
M_H2 = 2.016e-3
M_O2 = 0.032
# Molar Mass (kg/mol)

k_b = 1.38e-23
# Boltzmann Constant J/K

# v_p = np.sqrt((2 * R * T) / M_H2)  # probable speed
# v_avg = np.sqrt((8 * R * T) / (math.pi * M_H2))  # avg speed
# v_rms = np.sqrt((3 * R * T) / M_H2)  # root mean square speed


def P(v, M, T):
    return (
        4
        * np.pi
        * ((M / (2 * np.pi * R * T))) ** (3 / 2)
        * (v**2)
        * np.exp(-M * (v**2) / (2 * R * T))
    )


# P_p = P(v_p)
# P_avg = P(v_avg)
# P_rms = P(v_rms)

# n = np.array([v_rms, v_avg, v_rms])
# p = np.array([P_p, P_avg, P_rms])

# print(v_p)

"""if v_p<v_avg<v_rms:
    print(True)
else:
    print(False)
Checks if speeds were calculated properly"""

plt.xlabel("velocity (m/s)")
plt.ylabel("P(v)")
plt.title("Maxwells Speed Distribution")
plt.grid(True)

space = np.linspace(0, 10000, 1000)

for T in [10, 300, 1000]:
    plt.plot(space, P(space, M_H2, T))

# plt.plot(v_p, P_p)
# plt.plot(v_avg, P_avg)
# plt.plot(v_rms, P_rms)
plt.show()
