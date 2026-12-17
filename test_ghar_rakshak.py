"""Tests for GharRakshak AI simulated prototype."""
from main import Reading, RoutineModel, risk_score, alert_level, simulate_day, saving_estimate

R = RoutineModel()

def mk(**kw):
    base = dict(hour=10, minute=0, movement=True, gas_ppm=120, temp_c=30,
                humidity=50, light_lux=500, door_open=False, fan_on=False, kitchen_heat=False)
    base.update(kw)
    return Reading(**base)

def test_safe_normal():
    score, _ = risk_score(mk(), R, 0)
    assert score == 0 and alert_level(score) == "SAFE"

def test_gas_leak_critical_with_inactivity():
    score, reasons = risk_score(mk(gas_ppm=1450, movement=False, kitchen_heat=True), R, 60)
    assert score >= 70 and reasons

def test_long_inactivity_high():
    score, _ = risk_score(mk(movement=False), R, 150)
    assert score >= 35

def test_heat_risk():
    score, _ = risk_score(mk(temp_c=41.5), R, 0)
    assert score >= 25

def test_night_door():
    score, _ = risk_score(mk(hour=2, door_open=True, movement=False), R, 0)
    assert score >= 20

def test_day_simulation_shape():
    day = simulate_day()
    assert len(day) == 48
    assert any(r.gas_ppm > 1000 for r in day)      # demo gas event
    assert any(r.temp_c >= 40 for r in day)        # demo heat event

def test_saving_estimate():
    waste, kwh, rupees = saving_estimate(simulate_day())
    assert waste >= 0 and kwh >= 0 and rupees >= 0

if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"PASS {name}")
    print("All tests passed.")
