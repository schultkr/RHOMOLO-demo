from pathlib import Path

from rhomolo_demo import RHOMOLODemoModel, ShockSpec


def main() -> None:
    root = Path(__file__).resolve().parent
    baseline_path = root / "data" / "baseline.csv"
    output_path = root / "outputs" / "results.csv"

    model = RHOMOLODemoModel(sigma=2.2, demand_elasticity=0.7)
    baseline = model.load_baseline(baseline_path)

    shocks = [
        ShockSpec(region="RegionA", sector="Manufacturing", cost_shock_pct=0.06),
        ShockSpec(region="RegionB", sector="Manufacturing", cost_shock_pct=0.03),
    ]

    results = model.run(baseline, shocks)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(output_path, index=False)

    print("Simulation complete.")
    print(f"Results written to: {output_path}")
    print(results[["region", "sector", "baseline_output", "new_output", "delta_output"]])


if __name__ == "__main__":
    main()
