import pandas as pd

from rhomolo_demo import RHOMOLODemoModel, ShockSpec


def test_zero_shock_preserves_output() -> None:
    model = RHOMOLODemoModel()
    baseline = pd.DataFrame(
        {
            "region": ["R1"],
            "sector": ["S1"],
            "baseline_output": [100.0],
            "base_cost": [1.0],
            "trade_exposure": [0.2],
        }
    )

    result = model.run(baseline, [ShockSpec(region="R1", sector="S1", cost_shock_pct=0.0)])
    assert abs(result.loc[0, "new_output"] - 100.0) < 1e-9


def test_positive_cost_shock_reduces_output() -> None:
    model = RHOMOLODemoModel()
    baseline = pd.DataFrame(
        {
            "region": ["R1"],
            "sector": ["S1"],
            "baseline_output": [100.0],
            "base_cost": [1.0],
            "trade_exposure": [0.2],
        }
    )

    result = model.run(baseline, [ShockSpec(region="R1", sector="S1", cost_shock_pct=0.1)])
    assert result.loc[0, "new_output"] < 100.0
