# Weather Data Processor

A Python library for processing weather data. Part of the Weather Dashboard microservices architecture.

## Features

- Weather data models and schemas
- Data validation and transformation
- Temperature conversions
- Weather condition parsing

## Installation

```bash
pip install -e .
```

## Usage

```python
from weather_data_processor import WeatherData

data = WeatherData(
    temperature=72.5,
    humidity=65,
    condition="sunny"
)
```

## Testing

```bash
pytest tests/ -v
```
