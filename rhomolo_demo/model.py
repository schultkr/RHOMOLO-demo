from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class ShockSpec:
    region: str
    sector: str
    cost_shock_pct: float


class RHOMOLODemoModel:
    """Small RHOMOLO-style simulation scaffold for demos and testing."""

    def __init__(self, sigma: float = 2.0, demand_elasticity: float = 0.8):
        self.sigma = sigma
        self.demand_elasticity = demand_elasticity

    def load_baseline(self, csv_path: Path | str) -> pd.DataFrame:
        df = pd.read_csv(csv_path)
        required = {
            "region",
            "sector",
            "baseline_output",
            "base_cost",
            "trade_exposure",
        }
        missing = required - set(df.columns)
        if missing:
            missing_str = ", ".join(sorted(missing))
            raise ValueError(f"Missing required columns: {missing_str}")
        return df

    def run(self, baseline: pd.DataFrame, shocks: list[ShockSpec]) -> pd.DataFrame:
        out = baseline.copy()
        out["cost_shock_pct"] = 0.0

        for s in shocks:
            mask = (out["region"] == s.region) & (out["sector"] == s.sector)
            out.loc[mask, "cost_shock_pct"] = s.cost_shock_pct

        out["new_cost"] = out["base_cost"] * (1.0 + out["cost_shock_pct"])

        # Toy response: substitution plus demand channel dampened by trade exposure.
        cost_multiplier = np.power(out["new_cost"] / out["base_cost"], -self.sigma)
        demand_drag = 1.0 - self.demand_elasticity * out["cost_shock_pct"] * (1.0 + out["trade_exposure"])
        demand_drag = np.maximum(demand_drag, 0.05)

        out["output_multiplier"] = cost_multiplier * demand_drag
        out["new_output"] = out["baseline_output"] * out["output_multiplier"]
        out["delta_output"] = out["new_output"] - out["baseline_output"]

        return out
