import numpy as np
import matplotlib.pyplot as plt 

earth_radius = 6371
altitude = 500
orbit_radius = earth_radius + altitude

angle = np.linspace(0, 2 * np.pi, 500)

x = orbit_radius * np.cos(angle)
y = orbit_radius * np.sin(angle)

earth_x = earth_radius * np.cos(angle)
earth_y = earth_radius * np.sin(angle)

plt.figure(figsize=(7, 7))
plt.fill(earth_x, earth_y, color="skyblue", label="Earth")

plt.plot(x, y, color= "red", label= "Satellite Orbit")
plt.scatter([orbit_radius], [0], color="black", label="Satellite")

plt.title("Satellite Orbit Simulation")
plt.xlabel("X Position (km)")
plt.ylabel("Y Position (km)")
plt.axis("equal")
plt.grid(True)
plt.legend()
plt.show()