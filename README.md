# 🚦 Traffic Control Simulator

##  Project Overview

Traffic Control Simulator is a Python-based project that simulates a simplified urban traffic control system.

The project models roads, intersections, traffic lights, and different types of vehicles. It also simulates traffic monitoring and the detection of traffic violations using police officers, radars, and cameras.

The main goal is to demonstrate Object-Oriented Programming (OOP) concepts through a practical simulation.

##  Features

- **Road Management:** Models different road types and their traffic rules.
- **Vehicle Management:** Supports private, heavy, and emergency vehicles.
- **Traffic Lights:** Simulates traffic light states and transitions.
- **Intersections:** Represents intersections and their control systems.
- **Traffic Enforcement:** Uses police officers, radars, and cameras to monitor traffic.
- **Violation Detection:** Detects and records traffic violations, such as speeding and running red lights.
- **Simulation:** Runs a traffic simulation and displays its results.

## 🛠️ Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- Python `unittest` module

##  Project Structure

```text
traffic_control_simulator/
│
├── main.py
├── README.md
│
├── models/
│   ├── vehicle.py
│   ├── road.py
│   ├── intersection.py
│   ├── traffic_light.py
│   ├── district.py
│   └── scenario.py
│
├── enforcement/
│   ├── police.py
│   ├── radar.py
│   └── camera.py
│
├── records/
│   └── offence_register.py
│
├── simulation/
│   └── simulator.py
│
└── tests/
    ├── test_roads.py
    └── test_vehicles.py
```

## ⚙️ Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/pbrouabah-arch/traffic-control-simulator
```

### 2. Navigate to the project directory

```bash
cd traffic-control-simulator
```

### 3. Run the simulation

```bash
python main.py
```

##  Running Tests

To run the unit tests, execute:

```bash
python -m unittest discover -s tests -v
```

##  OOP Concepts Demonstrated

This project demonstrates several Object-Oriented Programming concepts:

- **Classes and Objects:** Representing vehicles, roads, intersections, and other entities.
- **Constructors:** Initializing objects with their attributes.
- **Encapsulation:** Organizing data and related methods within classes.
- **Inheritance:** Creating specialized vehicle classes from a base vehicle class.
- **Polymorphism:** Implementing different behaviors for different vehicle types.
- **Abstraction:** Separating the main simulation logic from individual components.

##  Academic Purpose

This project was developed as part of an Object-Oriented Programming practical project to apply programming concepts in a realistic traffic simulation scenario.

---

**Developed with Python 🐍**
