import numpy as np
import matplotlib.pyplot as plt

signal1 = np.array([
    0.012669,
    0.013778,
    0.015296,
    0.016449,
    0.017266,
    0.018494,
    0.019502,
    0.019568,
    0.020546,
    0.021517
])

std_signal2 = np.array([
    0.001576,
    0.002831,
    0.002698,
    0.003816,
    0.004851,
    0.002599,
    0.002458,
    0.004270,
    0.004291,
    0.003658
])

signal2 = np.array([
    6.941539,
    6.907616,
    6.869372,
    6.838990,
    6.811987,
    6.788995,
    6.765164,
    6.746637,
    6.728599,
    6.708712
])

std_signal1 = np.array([
    0.000999,
    0.001085,
    0.000894,
    0.001146,
    0.000972,
    0.000667,
    0.000806,
    0.000512,
    0.000886,
    0.000749
])


displacement = np.arange(len(signal1)) * 0.25

slope1 = np.polyfit(displacement, signal1, 1)[0]
slope2 = np.polyfit(displacement, signal2, 1)[0]
actual_gain = slope2 / slope1
print(actual_gain)
s1_zeroed_mv = (signal1 - signal1[0]) * 1000
s2_aligned_mv = ((signal2 - signal2[0]) / actual_gain) * 1000
std1_mv = std_signal1 * 1000
std2_raw_mv = std_signal2 * 1000
std2_referred_mv = (std_signal2 / abs(actual_gain)) * 1000

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Left plot: Signal 1
ax1.plot(displacement, signal1 * 1000, '-o')
ax1.set_title('Signal 1 (Unamplified)')
ax1.set_xlabel('Handle Turns')
ax1.set_ylabel('Bridge Voltage (mV)')
ax1.grid(True)

# Right plot: Signal 2
ax2.plot(displacement, signal2 * 1000, '-s', color='tab:orange')
ax2.set_title('Signal 2 (Amplified)')
ax2.set_xlabel('Handle Turns')
ax2.set_ylabel('Bridge Voltage (mV)')
ax2.grid(True)

fig.suptitle('Raw Signal Measurements')
plt.tight_layout()
plt.show()
plt.figure(figsize=(8, 5))

plt.plot(displacement, std_signal1 * 1000, '-o',
         label='STD Signal 1')

plt.plot(displacement, std_signal2 * 1000, '-s',
         label='STD Signal 2')

plt.title('Raw Signal Standard Deviations')
plt.xlabel('Handle Turns')
plt.ylabel('Standard Deviation (mV)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))

plt.errorbar(displacement, s1_zeroed_mv, yerr=std1_mv,
             fmt='-o', capsize=4, label='Signal 1 (Unamplified)')

plt.errorbar(displacement, s2_aligned_mv, yerr=std2_referred_mv,
             fmt='-s', capsize=4, label='Signal 2 (Gain-Adjusted)')

plt.title('Comparison of Signal 1 and Signal 2')
plt.xlabel('Handle Turns')
plt.ylabel('Bridge Voltage Change (mV)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))

plt.plot(displacement, std1_mv, '-o', label='STD Signal 1')
plt.plot(displacement, std2_raw_mv, '-^', label='STD Signal 2')
plt.plot(displacement, std2_referred_mv, '-s',
         label='STD Signal 2 (Gain-Adjusted)')

plt.title('Comparison of Standard Deviations')
plt.xlabel('Handle Turns')
plt.ylabel('Standard Deviation (mV)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()