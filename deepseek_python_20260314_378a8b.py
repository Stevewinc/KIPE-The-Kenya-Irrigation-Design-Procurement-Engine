import pytest
from irrigation_engine import IrrigationEngine

def test_crop_water_requirement_with_mock():
    engine = IrrigationEngine()
    # Mock fetch_eto to return 5.0
    import utils.weather
    utils.weather.fetch_eto = lambda lat,lon,date: 5.0
    
    result = engine.crop_water_requirement('maize', '2025-01-01', -1.28, 36.82, 'loamy')
    assert result == 6.0  # 5.0 * 1.2