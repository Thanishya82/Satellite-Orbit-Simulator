import tkinter as tk
from tkinter import ttk
from itertools import combinations

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ---------------- CONSTANTS ----------------

EARTH_RADIUS = 6371
MU = 398600
TIME_STEP = 20          # Simulated seconds per update
UPDATE_INTERVAL = 30     # Real milliseconds per update
ALIGNMENT_TOLERANCE = 2  # Degrees


# ---------------- INPUT FUNCTIONS ----------------

def get_count():
    while True:
        try:
            n = int(input("Number of satellites (2-20): "))
            if 2 <= n <= 20:
                return n
        except ValueError:
            pass
        print("Enter a whole number from 2 to 20.")


def get_altitude(number):
    while True:
        try:
            altitude = float(
                input(f"Enter altitude of Satellite {number} (km): ")
            )
            if np.isfinite(altitude) and altitude > 0:
                return altitude
        except ValueError:
            pass
        print("Enter a positive number.")


# ---------------- SATELLITE SETUP ----------------

n = get_count()

altitudes = [
    get_altitude(i + 1) for i in range(n)
]

radii = EARTH_RADIUS + np.array(altitudes)
speeds = np.sqrt(MU / radii)
periods = 2 * np.pi * np.sqrt(radii**3 / MU)
omega = 2 * np.pi / periods

print("\nSATELLITE DETAILS")

for i in range(n):
    print(
        f"Satellite {i + 1}: "
        f"Altitude = {altitudes[i]:g} km, "
        f"Speed = {speeds[i]:.2f} km/s, "
        f"Period = {periods[i] / 60:.2f} min"
    )

# Calculate alignment periods for all satellite pairs.
pairs = []

for i, j in combinations(range(n), 2):
    difference = abs(omega[i] - omega[j])

    if np.isclose(omega[i], omega[j], rtol=1e-10, atol=0):
        alignment_period = None
    else:
        alignment_period = 2 * np.pi / difference

    pairs.append((i, j, alignment_period))


# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("Multi-Satellite Orbit Simulator")
root.geometry("1100x800")

fig, ax = plt.subplots(figsize=(8, 7))
fig.subplots_adjust(bottom=0.13)

angle = np.linspace(0, 2 * np.pi, 500)

ax.fill(
    EARTH_RADIUS * np.cos(angle),
    EARTH_RADIUS * np.sin(angle),
    color="skyblue",
    label="Earth"
)

colors = plt.cm.turbo(np.linspace(0, 1, n))
satellites = []

for i in range(n):
    ax.plot(
        radii[i] * np.cos(angle),
        radii[i] * np.sin(angle),
        color=colors[i],
        linewidth=1
    )

    marker, = ax.plot(
        [], [], "o",
        color=colors[i],
        markersize=7,
        label=f"Satellite {i + 1}"
    )
    satellites.append(marker)

limit = max(radii) * 1.15

ax.set_xlim(-limit, limit)
ax.set_ylim(-limit, limit)
ax.set_aspect("equal")
ax.set_title("Multi-Satellite Orbit Simulator")
ax.set_xlabel("X Position (km)")
ax.set_ylabel("Y Position (km)")
ax.grid(True)
ax.legend(loc="upper right", fontsize=7)

dashboard = ax.text(
    0.02, 0.02, "",
    transform=ax.transAxes,
    fontsize=10,
    verticalalignment="bottom",
    bbox=dict(facecolor="white", alpha=0.9)
)

canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(fill="both", expand=True)

# Create alignment lines once and update their positions.
alignment_lines = []

for i, j, period in pairs:
    line, = ax.plot(
        [], [],
        color="gold",
        linestyle="--",
        linewidth=2,
        zorder=5
    )
    alignment_lines.append(line)


# ---------------- HISTORY WINDOW ----------------

history_window = tk.Toplevel(root)
history_window.title("Aligned Satellites History")
history_window.geometry("500x280")

ttk.Label(
    history_window,
    text="Aligned Satellites History",
    font=("Arial", 15, "bold")
).pack(pady=12)

history_box = ttk.Combobox(
    history_window,
    state="readonly",
    width=52
)
history_box.pack(padx=15, pady=8)

history_details = tk.StringVar(
    value="Waiting for the first alignment..."
)

ttk.Label(
    history_window,
    textvariable=history_details,
    justify="left",
    wraplength=450
).pack(padx=15, pady=12)

history = []
previous_counts = [0] * len(pairs)
elapsed = 0
running = True


def show_selected_event(event=None):
    index = history_box.current()

    if 0 <= index < len(history):
        item = history[index]

        names = ", ".join(
            f"Satellite {i + 1}"
            for i in sorted(item["satellites"])
        )

        history_details.set(
            f"Aligned satellites: {names}\n"
            f"Elapsed time: {item['time'] / 3600:.4f} hours"
        )


def refresh_history():
    entries = [
        f"Event {k + 1} - {item['time'] / 3600:.4f} h"
        for k, item in enumerate(history)
    ]

    history_box["values"] = entries

    if entries:
        history_box.current(len(entries) - 1)
        show_selected_event()


history_box.bind("<<ComboboxSelected>>", show_selected_event)


# ---------------- SIMULATION LOOP ----------------

def update():
    global elapsed

    angles = omega * elapsed

    x = radii * np.cos(angles)
    y = radii * np.sin(angles)

    # Update satellite positions.
    for i, marker in enumerate(satellites):
        marker.set_data([x[i]], [y[i]])

    new_events = []

    for p, (i, j, period) in enumerate(pairs):

        # Detect new alignment crossings.
        if period is not None:
            count = int(np.floor(elapsed / period))

            for crossing in range(previous_counts[p] + 1, count + 1):
                new_events.append((crossing * period, i, j))

            previous_counts[p] = count

        # Show dotted line when angular separation is small.
        difference = (
            angles[i] - angles[j] + np.pi
        ) % (2 * np.pi) - np.pi

        separation = abs(np.degrees(difference))

        if separation <= ALIGNMENT_TOLERANCE:
            alignment_lines[p].set_data(
                [x[i], x[j]],
                [y[i], y[j]]
            )
        else:
            alignment_lines[p].set_data([], [])

    # Group simultaneous pair alignments into one event.
    new_events.sort()

    for event_time, i, j in new_events:
        if history and abs(history[-1]["time"] - event_time) < 1:
            history[-1]["satellites"].update([i, j])
        else:
            history.append({
                "time": event_time,
                "satellites": {i, j}
            })

    if new_events:
        refresh_history()

    dashboard.set_text(
        f"Elapsed since launch: {elapsed / 3600:.2f} hours\n"
        f"Alignment events: {len(history)}\n"
        f"Satellites: {n}"
    )

    canvas.draw_idle()

    elapsed += TIME_STEP

    if running:
        root.after(UPDATE_INTERVAL, update)


def close_simulation():
    global running
    running = False
    plt.close(fig)
    root.destroy()


root.protocol("WM_DELETE_WINDOW", close_simulation)

# Closing the history window hides it rather than stopping the simulation.
history_window.protocol(
    "WM_DELETE_WINDOW",
    history_window.withdraw
)

ttk.Button(
    root,
    text="Show Aligned Satellites History",
    command=history_window.deiconify
).pack(pady=5)

update()
root.mainloop()