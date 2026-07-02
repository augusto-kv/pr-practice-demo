from carbon_calc import kwh_to_co2_kg


def test_zero_kwh_returns_zero():
    assert kwh_to_co2_kg(0) == 0


def test_typical_usage():
    assert kwh_to_co2_kg(100) == 8.17
