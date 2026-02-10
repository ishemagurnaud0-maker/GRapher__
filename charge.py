import numpy as np

import matplotlib.pyplot as plt

print("=" * 35)
print("      CHARGE & CURRENT CALCULATOR")
print("=" * 35)

Qo = float(input("Enter Max Charge Qo (in µC): ")) * 1e-6 # converting µC to C
omega_n = float(input("Enter Angular Frequency (n × π rad/s), enter n: "))
omega = omega_n * np.pi

T = 2 * np.pi / omega
t = np.linspace(0, 2*T, 1000)

Q = Qo * np.sin(omega * t)
I = Qo * omega * np.cos(omega * t)

print("=" * 35)
print("           RESULTS")
print("=" * 35)
print(f"Period        T  = {T:.6f} s")
print(f"Period        T  = {T*1000:.4f} ms")
print(f"Max Charge    Qo = {Qo*1e6:.2f} µC")
print(f"Max Current   Io = {Qo*omega:.6f} A")
print(f"Max Current   Io = {Qo*omega*1000:.4f} mA")
print("=" * 35)

# Plotting all the necessary graphs
plt.figure(1)
plt.title('Charge Variation')
plt.xlabel('Time (s)')
plt.ylabel('Charge (C)')
plt.plot(t, Q, color='blue')
plt.grid(True)

plt.figure(2)
plt.title('Current Variation')
plt.xlabel('Time (s)')
plt.ylabel('Current (A)')
plt.plot(t, I, color='red')
plt.grid(True)

plt.show()
