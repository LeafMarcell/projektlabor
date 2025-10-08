import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button, RadioButtons

# === BIZTONSÁGOS FELHASZNÁLÓI BEMENET ===
while True:
    vals = input("Add meg a téglatest (felület) méreteit (pl. 100 100 vagy csak 100): ").split()
    try:
        if len(vals) == 1:
            Lx = Ly = float(vals[0])
            break
        elif len(vals) == 2:
            Lx, Ly = map(float, vals)
            break
        else:
            print("❌ Kérlek, írj be egy vagy két számot (pl. 50 80 vagy csak 50)!")
    except ValueError:
        print("❌ Hibás formátum! Csak számokat írj be, pl. 100 100 vagy 50!")

# --- Háló létrehozása ---
nx, ny = 60, 60
x = np.linspace(0, Lx, nx)
y = np.linspace(0, Ly, ny)
X, Y = np.meshgrid(x, y)

# Shepard-féle súlyfüggvény
def sigma2(X, Y, alpha, beta, lam):
    d = np.sqrt(X**2 + Y**2)
    d = np.maximum(d, 1e-6)
    return (1 / (d ** alpha)) * np.exp(-lam * (d ** beta))

# --- Kezdeti paraméterek ---
alpha0, beta0, lam0 = 1.5, 2.0, 0.5
Z = sigma2(X, Y, alpha0, beta0, lam0)

# --- Ábra létrehozása és elrendezés ---
fig = plt.figure(figsize=(10,7))
plt.subplots_adjust(bottom=0.25, left=0.1, right=0.95, top=0.95)

ax = fig.add_subplot(111, projection='3d')
current_cmap = ['jet']

# --- Kezdeti 3D felület ---
surf = ax.plot_surface(X, Y, Z, cmap=current_cmap[0], edgecolor='none', alpha=0.9)
ax.scatter(X, Y, Z, color='k', s=5)
ax.contour(X, Y, Z, zdir='z', offset=Z.min(), cmap=current_cmap[0])
ax.set_xlabel("X [egység]")
ax.set_ylabel("Y [egység]")
ax.set_zlabel(r"$\sigma_2(d)$")
ax.set_title("Shepard-féle súlyfüggvény 3D felülete")
fig.colorbar(surf, shrink=0.6, aspect=10, label=r"$\sigma_2(d)$")

# --- Csúszkák (a 3D kép alatt) ---
ax_alpha = plt.axes([0.15, 0.10, 0.65, 0.02])
ax_beta  = plt.axes([0.15, 0.07, 0.65, 0.02])
ax_lambda= plt.axes([0.15, 0.04, 0.65, 0.02])

s_alpha = Slider(ax_alpha, r'α', 0.5, 3.0, valinit=alpha0)
s_beta = Slider(ax_beta, r'β', 0.5, 3.0, valinit=beta0)
s_lambda = Slider(ax_lambda, r'λ', 0.1, 1.5, valinit=lam0)

# --- Frissítés funkció ---
def update(val):
    a, b, l = s_alpha.val, s_beta.val, s_lambda.val
    ax.clear()
    Z = sigma2(X, Y, a, b, l)
    surf = ax.plot_surface(X, Y, Z, cmap=current_cmap[0], edgecolor='none', alpha=0.9)
    ax.scatter(X, Y, Z, color='k', s=5)
    ax.contour(X, Y, Z, zdir='z', offset=Z.min(), cmap=current_cmap[0])
    ax.set_xlabel("X [egység]")
    ax.set_ylabel("Y [egység]")
    ax.set_zlabel(r"$\sigma_2(d)$")
    ax.set_title(f"α={a:.2f}, β={b:.2f}, λ={l:.2f}")
    plt.draw()

for s in [s_alpha, s_beta, s_lambda]:
    s.on_changed(update)

# --- Színskála választó (oldalt) ---
ax_color = plt.axes([0.82, 0.35, 0.12, 0.25])
radio = RadioButtons(ax_color, ('jet', 'plasma', 'viridis', 'coolwarm', 'turbo'))
def change_cmap(label):
    current_cmap[0] = label
    update(None)
radio.on_clicked(change_cmap)

# --- Forgatás gomb ---
ax_rotate = plt.axes([0.82, 0.25, 0.12, 0.05])
btn_rotate = Button(ax_rotate, 'Forgatás')
def rotate(event):
    for angle in range(0, 360, 3):
        ax.view_init(elev=30, azim=angle)
        plt.pause(0.01)
btn_rotate.on_clicked(rotate)

# --- Mentés gomb ---
ax_save = plt.axes([0.82, 0.15, 0.12, 0.05])
btn_save = Button(ax_save, 'Mentés')
def save_fig(event):
    plt.savefig("3D_surface_plot.png", dpi=300, bbox_inches='tight')
    print("Mentve: 3D_surface_plot.png")
btn_save.on_clicked(save_fig)

plt.show()
