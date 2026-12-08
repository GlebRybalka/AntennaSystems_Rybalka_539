import numpy as np
import matplotlib.pyplot as plt


lam_cm = 3.6
a_cm = 15.0
b_cm = 15.0
lam = lam_cm / 100
a = a_cm / 100
b = b_cm / 100

theta_deg = np.linspace(-90, 90, 36001)
theta = np.radians(theta_deg)


def pattern(D):
    u = np.pi * D / lam * np.sin(theta)
    return np.abs(np.sinc(u / np.pi))

F_E = pattern(a)
F_H = pattern(b)
level = 1 / np.sqrt(2)

def positive_half_angle(F):
    ids = np.where(theta_deg >= 0)[0]
    i = ids[np.where(F[ids] <= level)[0][0]]
    return np.interp(level, [F[i], F[i-1]], [theta_deg[i], theta_deg[i-1]])

theta_E = positive_half_angle(F_E)
theta_H = positive_half_angle(F_H)
print(f"lambda = {lam_cm:.2f} cm; a = {a_cm:.2f} cm; b = {b_cm:.2f} cm")
print(f"HPBW E = {2*theta_E:.2f} degrees")
print(f"HPBW H = {2*theta_H:.2f} degrees")
print(f"First null angle = {np.degrees(np.arcsin(lam/a)):.2f} degrees")

plt.figure(figsize=(9, 5))
plt.plot(theta_deg, F_E, label="F_E(theta)")
plt.plot(theta_deg, F_H, "--", label="F_H(theta)")
plt.axhline(level, linestyle=":", label="0.707")
plt.xlabel("theta, degrees")
plt.ylabel("Normalized amplitude")
plt.title("Linear radiation pattern")
plt.xlim(-60, 60)
plt.ylim(0, 1.05)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("LR3_linear.png", dpi=300)

fig = plt.figure(figsize=(7, 7))
ax = fig.add_subplot(111, projection="polar")
t = np.radians(theta_deg)
ax.plot(t, F_E, label="F_E(theta)")
ax.plot(t, F_H, "--", label="F_H(theta)")
ax.set_theta_zero_location("N")
ax.set_theta_direction(-1)
ax.set_thetamin(-90); ax.set_thetamax(90)
ax.set_title("Polar radiation patterns")
ax.grid(True); ax.legend(loc="lower left")
fig.tight_layout()
fig.savefig("LR3_polar.png", dpi=300)
plt.show()
