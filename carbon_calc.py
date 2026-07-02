# Average grid emission factor (kg CO2 per kWh), Brazil approximate value.
EMISSION_FACTOR_KG_PER_KWH = 0.0817


def kwh_to_co2_kg(kwh: float) -> float:
    """Convert energy usage in kWh to estimated CO2 emissions in kg."""
    if kwh < 0:
        raise ValueError("kwh must be non-negative")
    return round(kwh * EMISSION_FACTOR_KG_PER_KWH, 4)
