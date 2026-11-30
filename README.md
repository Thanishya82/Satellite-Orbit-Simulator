
# Satellite Orbit Simulator

A Python-based interactive satellite orbit simulator that visualizes multiple satellites moving around Earth, calculates orbital parameters, and records satellite alignment events.

## Features

- Simulate 2–20 satellites with user-defined altitudes.
- Visualize satellite orbits and movement around Earth.
- Calculate orbital radius, speed, and period.
- Detect satellite alignments.
- Maintain a history of alignment events.
- View aligned satellites and elapsed simulation time.
- Validate orbital calculations using unit tests.

## Technologies Used

- Python
- NumPy
- Matplotlib
- Tkinter
- unittest

## Project Structure

    Satellite-Orbit-Simulator/
    |
    |-- orbit_simulator.py
    |-- orbit_math.py
    |-- test_orbit_math.py
    |-- requirements.txt
    |-- .gitignore
    |-- README.md

## Installation

Clone the repository:

    git clone https://github.com/Thanishya82/Satellite-Orbit-Simulator.git

Navigate to the project folder:

    cd Satellite-Orbit-Simulator

Install the required dependencies:

    py -m pip install -r requirements.txt

## How to Run

Run the simulator:

    py orbit_simulator.py

Enter the number of satellites and their altitudes when prompted.

The simulation window will display the satellites moving around Earth.

Use the alignment history window to view recorded alignment events.

## Orbital Calculations

The simulator uses a simplified circular-orbit model.

- Orbital radius: r = R + h
- Orbital speed: v = sqrt(mu / r)
- Orbital period: T = 2 * pi * sqrt(r^3 / mu)
- Alignment recurrence: Ta = (T1 * T2) / abs(T2 - T1)

Where:

- R = Earth's radius (6371 km)
- h = Satellite altitude in km
- mu = Earth's gravitational parameter (398600 km^3/s^2)
- T1 and T2 = Orbital periods of two satellites

## Testing

Run the unit tests:

    py -m unittest test_orbit_math.py -v

The tests verify orbital calculations, alignment recurrence, equal-altitude behavior, and input validation.

## Model Assumptions

- Satellites follow circular, coplanar orbits.
- All satellites start at the same angular position.
- Earth's gravitational parameter is constant.
- Atmospheric drag and orbital perturbations are not considered.
- The simulator is intended for educational purposes.

## Screenshots

### Satellite Orbit Visualization
![Satellite Orbit Simulator](screenshots/simulator.png)

### Alignment Event History
![Alignment History](screenshots/history.png)

### Satellite Alignment
![Satellite Alignment](screenshots/alignment.png)


## Author

R. Siva Thanishya
