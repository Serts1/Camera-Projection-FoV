import numpy as np
import matplotlib.pyplot as plt

# Ενεργοποίηση Dark Theme για να μοιάζει 100% με το MATLAB!
plt.style.use('dark_background')

# ==========================================
# 1. Παράμετροι Κάμερας & Πίνακας K
# ==========================================
print("--- Αρχικοποίηση Μοντέλου Κάμερας ---")
f = 0.001
pw = 1e-5
ph = 1e-5
u0, v0 = 640, 480
W_img, H_img = 1280, 960

K = np.array([
    [f/pw, 0, u0],
    [0, f/ph, v0],
    [0, 0, 1]
])

# ==========================================
# 2. Ορισμός 3D Σημείων
# ==========================================
Pc = np.array([
    [0.366, 1, 1.36],
    [-0.134, 1, 2.2321],
    [0.366, -1, 1.366]
]).T

theta = 2 * np.pi / 3
R1 = np.array([
    [np.cos(theta), 0, np.sin(theta)],
    [0, 1, 0],
    [-np.sin(theta), 0, np.cos(theta)]
])
t1 = np.array([0, 0, 1])

Pw = R1 @ Pc + t1[:, np.newaxis]
P_world_hom = np.vstack((Pw, np.ones((1, 3))))

# ==========================================
# 3. Προβολή: Κάμερα 1
# ==========================================
Tc1 = np.eye(4)
Tc1[:3, :3] = R1
Tc1[:3, 3] = t1
C1 = K @ np.hstack((np.eye(3), np.zeros((3, 1)))) @ np.linalg.inv(Tc1)

p_hom_1 = C1 @ P_world_hom
p_pix_1 = p_hom_1[:2, :] / p_hom_1[2, :]

# ==========================================
# 4. Προβολή: Κάμερα 2
# ==========================================
theta_new = np.pi
R2 = np.array([
    [1, 0, 0],
    [0, np.cos(theta_new), -np.sin(theta_new)],
    [0, np.sin(theta_new), np.cos(theta_new)]
])
t2 = np.array([1.5, 0, 1])

Tc2 = np.eye(4)
Tc2[:3, :3] = R2
Tc2[:3, 3] = t2
C2 = K @ np.hstack((np.eye(3), np.zeros((3, 1)))) @ np.linalg.inv(Tc2)

p_hom_2 = C2 @ P_world_hom
p_pix_2 = p_hom_2[:2, :] / p_hom_2[2, :]

# ==========================================
# 5. Οπτικοποίηση (Ακριβές Αντίγραφο MATLAB)
# ==========================================
# Γράφημα 1: 3D Απεικόνιση
fig1 = plt.figure('3D Απεικόνιση: Πορεία Ρομπότ και Κάμερες', figsize=(10, 8))
ax = fig1.add_subplot(111, projection='3d')

# Σημεία Pw (Κόκκινοι κύκλοι χωρίς γέμισμα, όπως στο MATLAB)
ax.plot(Pw[0, :], Pw[1, :], Pw[2, :], 'ro', markersize=8, markerfacecolor='none', markeredgewidth=2, label='Σημεία Pw')

# Ευθείες πορείας
ax.plot([Pw[0, 0], Pw[0, 1]], [Pw[1, 0], Pw[1, 1]], [Pw[2, 0], Pw[2, 1]], 'b-', linewidth=2, label='Ευθεία 1')
ax.plot([Pw[0, 1], Pw[0, 2]], [Pw[1, 1], Pw[1, 2]], [Pw[2, 1], Pw[2, 2]], '#00FF00', linewidth=2, label='Ευθεία 2')

# Κάμερα 1 (Κόκκινο τετράγωνο και βελάκι/quiver)
ax.plot([t1[0]], [t1[1]], [t1[2]], 'rs', markersize=8, label='Κάμερα 1')
ax.quiver(t1[0], t1[1], t1[2], R1[0, 2], R1[1, 2], R1[2, 2], length=0.6, color='r', arrow_length_ratio=0.15)

# Κάμερα 2 (Πράσινο τετράγωνο και βελάκι/quiver)
ax.plot([t2[0]], [t2[1]], [t2[2]], 'gs', markersize=8, label='Κάμερα 2')
ax.quiver(t2[0], t2[1], t2[2], R2[0, 2], R2[1, 2], R2[2, 2], length=0.6, color='g', arrow_length_ratio=0.15)

ax.set_title('3D Απεικόνιση: Πορεία Ρομπότ και Κάμερες', color='white')
ax.set_xlabel('X (m)'); ax.set_ylabel('Y (m)'); ax.set_zlabel('Z (m)')
ax.legend(facecolor='black', edgecolor='white')

# Γράφημα 2: Προβολή στο Επίπεδο της Κάμερας (2D)
fig2 = plt.figure('Προβολή στο Επίπεδο της Κάμερας', figsize=(10, 8))
plt.title('Προβολή στο Επίπεδο της Κάμερας (Pixels)', color='white')
plt.xlim(0, W_img)
plt.ylim(H_img, 0) # Ο άξονας Y στην εικόνα μετράει προς τα κάτω
plt.xlabel('u (pixels)')
plt.ylabel('v (pixels)')
plt.grid(True, linestyle='--', alpha=0.3)

# Πλαίσιο εικόνας
plt.plot([0, W_img, W_img, 0, 0], [0, 0, H_img, H_img, 0], 'w-', linewidth=2)

# Κάμερα 1
plt.plot(p_pix_1[0, :], p_pix_1[1, :], 'rx', markersize=12, markeredgewidth=2, label='Κάμερα 1')
for i in range(3):
    plt.text(p_pix_1[0, i] + 15, p_pix_1[1, i], f'P{i+1}', color='red', fontsize=12)

# Κάμερα 2
plt.plot(p_pix_2[0, :], p_pix_2[1, :], 'go', markersize=10, markeredgewidth=2, label='Κάμερα 2')
for i in range(3):
    plt.text(p_pix_2[0, i] + 15, p_pix_2[1, i], f'P{i+1}', color='green', fontsize=12)

plt.legend(facecolor='black', edgecolor='white')
plt.show()