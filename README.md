# CO2 Calculator

A tiny Python utility to calculate estimated CO2 emissions from electricity usage.

## Usage

```python
from carbon_calc import kwh_to_co2_kg

emissions = kwh_to_co2_kg(100)  # 100 kWh
print(emissions)
```

## Running tests

```bash
python -m pytest
```
