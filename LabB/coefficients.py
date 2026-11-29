import numpy as np
import matplotlib.pyplot as plt

fbg_t_data  = [(30, 1540.051331), (30, 1540.073578), (40, 1540.118073), (40, 1540.109283),
               (50, 1540.237),    (50, 1540.227661), (60, 1540.346039), (60, 1540.339172),
               (70, 1540.461945), (70, 1540.455353)]
fbg_b1_data = [(30, 1560.208496), (30, 1560.226624), (40, 1560.295563), (40, 1560.271118),
               (50, 1560.324127), (50, 1560.273315), (60, 1560.364227), (60, 1560.28952),
               (70, 1560.372742), (70, 1560.348846)]

t_arr  = np.array(fbg_t_data)
b1_arr = np.array(fbg_b1_data)

reference_temperature = t_arr[0, 0]
lambda_B_t  = t_arr[0, 1]
lambda_B_b1 = b1_arr[0, 1]

slope_up,   _ = np.polyfit(t_arr[0::2, 0], t_arr[0::2, 1], deg=1)
slope_down, _ = np.polyfit(t_arr[1::2, 0], t_arr[1::2, 1], deg=1)

temperature_sensitivity = slope_up * 1000 #[pm/°C]
temperature_coefficient = slope_up / lambda_B_t   # ξ [1/°C]

Pe = 0.22
K  = 1 - Pe                           
S  = lambda_B_b1 * K * 1e-3           # [pm/με]  (λ_B in nm → ×1000 pm; per με → ×1e-6; net ×1e-3)

print(f'Temperature sensitivity  : {temperature_sensitivity:.4f} pm/°C')
print(f'Temperature coefficient ξ: {temperature_coefficient:.4e} 1/°C')
print(f'Strain coefficient      K: {K:.4f}')
print(f'Strain sensitivity      S: {S:.4f} pm/με')

temps_up   = b1_arr[0::2, 0]
temps_down = b1_arr[1::2, 0]
b1_lambda_up   = b1_arr[0::2, 1]
b1_lambda_down = b1_arr[1::2, 1]

b1_strain_up   = b1_lambda_up   - lambda_B_b1 * temperature_coefficient * (temps_up   - reference_temperature)
b1_strain_down = b1_lambda_down - lambda_B_b1 * temperature_coefficient * (temps_down - reference_temperature)

coef_up   = np.polyfit(temps_up,   b1_strain_up,   1)
coef_down = np.polyfit(temps_down, b1_strain_down, 1)
T_fit = np.linspace(29, 71, 200)

# ── Plot ──────────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(8, 5))

# Raw lambda_peak
ax.plot(temps_up, b1_lambda_up,   'o-',  color='#d62728', linewidth=2,   label='λ_peak — Up')
ax.plot(temps_up, b1_lambda_down, 's--', color='black',   linewidth=1.5, label='λ_peak — Down')

# Strain-only points
ax.plot(temps_up, b1_strain_up,   'o-',  color='#1f77b4', linewidth=2,   label='λ_strain — Up')
ax.plot(temps_up, b1_strain_down, 's--', color='steelblue', linewidth=1.5, label='λ_strain — Down')

# Linear fit lines
ax.plot(T_fit, np.polyval(coef_up,   T_fit), '-',  color='#1f77b4',  linewidth=1.2,
        alpha=0.7, label=f'Fit Up   (slope = {coef_up[0]*1e3:.2f} pm/°C)')
ax.plot(T_fit, np.polyval(coef_down, T_fit), '--', color='steelblue', linewidth=1.2,
        alpha=0.7, label=f'Fit Down (slope = {coef_down[0]*1e3:.2f} pm/°C)')

ax.set_title(f'FBG_B1 — K = {K:.2f}, S = {S:.3f} pm/με')
ax.set_xlabel('Temperature (°C)')
ax.set_ylabel('Peak Wavelength λ (nm)')
ax.legend(fontsize=8)
ax.grid(True, linestyle='--', alpha=0.5)
ax.ticklabel_format(useOffset=False, style='plain', axis='y')

plt.tight_layout()
plt.show()