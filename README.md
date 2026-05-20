# Compound Interest Simulator

Tool for simulating portfolio growth with compound interest,
periodic contributions and multiple scenario comparison.

## Utilities

- Simulation with or without periodic contributions
- Multiple scenario comparison
- Calculates NVP and IRR for every scenario 
- Plot and table visualization
- Export data to JSON

## Installation

```bash
pip install -r requirements.txt
```

## Use

```bash
python main.py
```

## Structure

```
compound-interest-simulator/
├── main.py          # Entry point
├── simulator.py     # Math logic
├── visualization.py  # Graphs and tables
├── export.py    # Exports to JSON
└── requirements.txt
```