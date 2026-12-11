# Traffic Control Simulator

A Python OOP practical project that models a small one-way road network, vehicles,
traffic lights, enforcement devices, offence registration and detection statistics.

## Requirements
- Python 3.10 or newer
- No third-party packages required

## Run
From the project root:

```bash
python main.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Main architecture
- `models/`: district, roads, intersections, traffic lights, vehicles and scenarios.
- `enforcement/`: police officers, radars and red-light cameras.
- `simulation/`: second-by-second simulation engine.
- `records/`: committed and reported offence register.
- `tests/`: basic unit tests.

## OOP concepts demonstrated
- Encapsulation: vehicle state and offence records are managed through methods.
- Inheritance: private, heavy and emergency vehicles extend `Vehicle`.
- Polymorphism: vehicle subclasses use different legal-speed rules.
- Abstraction: common vehicle and police-officer interfaces define shared behaviour.

## Important modelling note
This is an educational, simplified implementation of the supplied practical-work
specification. It provides a working foundation, but some detailed traffic rules
(e.g. full multi-road queue arbitration and all traffic-officer priority cases)
can be extended and tested further.
