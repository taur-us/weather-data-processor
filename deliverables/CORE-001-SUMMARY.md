# CORE-001: Create Shared Weather Data Models

## Summary
Created Python dataclasses for weather data models in the weather-data-processor library.

## Models Implemented

### Location (`src/models.py:12`)
Geographic location representation with validation.
- **Fields**: `city`, `country`, `lat`, `lon`
- **Validation**: Non-empty city/country, lat in [-90, 90], lon in [-180, 180]

### WeatherData (`src/models.py:35`)
Weather conditions at a point in time.
- **Fields**: `temperature`, `humidity`, `condition`, `wind_speed`, `timestamp`
- **Validation**: humidity in [0, 100], non-empty condition, non-negative wind_speed, datetime timestamp

### DailyForecast (`src/models.py:60`)
Single day weather forecast.
- **Fields**: `date`, `high_temp`, `low_temp`, `condition`, `precipitation_chance` (default 0.0)
- **Validation**: high_temp >= low_temp, non-empty condition, precipitation_chance in [0, 100]

### Forecast (`src/models.py:92`)
Weather forecast for a location.
- **Fields**: `location` (Location), `daily_forecasts` (List[DailyForecast]), `generated_at` (Optional[datetime])
- **Validation**: Type checks for location and daily_forecasts entries, auto-sets generated_at if not provided

## Files Changed
- `src/models.py` - New file with all dataclass definitions
- `src/__init__.py` - Updated with model exports
- `tests/test_models.py` - Comprehensive test suite (26 tests)

## Test Results
All 26 tests pass:
- 6 Location tests
- 7 WeatherData tests
- 6 DailyForecast tests
- 7 Forecast tests

## Usage Example
```python
from src import Location, WeatherData, DailyForecast, Forecast
from datetime import datetime

# Create a location
loc = Location(city="New York", country="US", lat=40.7128, lon=-74.0060)

# Create weather data
weather = WeatherData(
    temperature=25.5,
    humidity=65.0,
    condition="sunny",
    wind_speed=5.5,
    timestamp=datetime.now()
)

# Create a forecast
forecast = Forecast(
    location=loc,
    daily_forecasts=[
        DailyForecast(
            date=datetime(2024, 1, 15),
            high_temp=25.0,
            low_temp=15.0,
            condition="partly cloudy",
            precipitation_chance=30.0
        )
    ]
)
```

## Acceptance Criteria Met
- [x] WeatherData dataclass with temperature, humidity, condition, wind_speed, timestamp
- [x] Location dataclass with city, country, lat, lon
- [x] Forecast dataclass with location and daily_forecasts list
- [x] Type hints on all fields
- [x] Basic validation in `__post_init__` methods
- [x] Created in src/models.py
