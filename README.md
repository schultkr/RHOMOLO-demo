# RHOMOLO Demo Repository

This repository provides a lightweight, runnable RHOMOLO-style demo model.
It is not the full official RHOMOLO implementation. Instead, it offers a compact economic simulation workflow you can run, inspect, and extend.

## What this demo does

- Loads a baseline table for regions and sectors.
- Applies a policy shock (cost increase) to selected region-sector pairs.
- Computes a simple output response with substitution and demand elasticity terms.
- Writes results to `outputs/results.csv`.

## Quick start

1. Create and activate a virtual environment (recommended).
2. Install dependencies:

   pip install -r requirements.txt

3. Run the demo:

   python run_demo.py

4. Inspect outputs:

   - `outputs/results.csv`

## Repository structure

- `rhomolo_demo/model.py`: core simulation logic
- `run_demo.py`: entry-point script
- `data/baseline.csv`: small sample baseline dataset
- `tests/test_model.py`: basic unit tests

## Notes

- This is a pedagogical model scaffold for demos and prototyping.
- Replace the toy behavioral equations with your preferred RHOMOLO calibration and equations.
