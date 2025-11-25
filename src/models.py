"""Weather data models for the weather-data-processor library."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass
class Location:
    """Represents a geographic location.

    Attributes:
        city: Name of the city.
        country: Country code or name.
        lat: Latitude coordinate (-90 to 90).
        lon: Longitude coordinate (-180 to 180).
    """
    city: str
    country: str
    lat: float
    lon: float

    def __post_init__(self) -> None:
        """Validate location data after initialization."""
        if not self.city or not self.city.strip():
            raise ValueError("City name cannot be empty")
        if not self.country or not self.country.strip():
            raise ValueError("Country cannot be empty")
        if not -90 <= self.lat <= 90:
            raise ValueError(f"Latitude must be between -90 and 90, got {self.lat}")
        if not -180 <= self.lon <= 180:
            raise ValueError(f"Longitude must be between -180 and 180, got {self.lon}")


@dataclass
class WeatherData:
    """Represents weather conditions at a point in time.

    Attributes:
        temperature: Temperature value (in Celsius by default).
        humidity: Relative humidity percentage (0-100).
        condition: Weather condition description (e.g., "sunny", "cloudy", "rainy").
        wind_speed: Wind speed (in m/s by default).
        timestamp: When this weather data was recorded.
    """
    temperature: float
    humidity: float
    condition: str
    wind_speed: float
    timestamp: datetime

    def __post_init__(self) -> None:
        """Validate weather data after initialization."""
        if not 0 <= self.humidity <= 100:
            raise ValueError(f"Humidity must be between 0 and 100, got {self.humidity}")
        if not self.condition or not self.condition.strip():
            raise ValueError("Condition cannot be empty")
        if self.wind_speed < 0:
            raise ValueError(f"Wind speed cannot be negative, got {self.wind_speed}")
        if not isinstance(self.timestamp, datetime):
            raise TypeError(f"Timestamp must be a datetime object, got {type(self.timestamp)}")


@dataclass
class DailyForecast:
    """Represents a single day's weather forecast.

    Attributes:
        date: The date of the forecast.
        high_temp: Expected high temperature.
        low_temp: Expected low temperature.
        condition: Expected weather condition.
        precipitation_chance: Chance of precipitation (0-100).
    """
    date: datetime
    high_temp: float
    low_temp: float
    condition: str
    precipitation_chance: float = 0.0

    def __post_init__(self) -> None:
        """Validate daily forecast data after initialization."""
        if self.high_temp < self.low_temp:
            raise ValueError(
                f"High temperature ({self.high_temp}) cannot be less than "
                f"low temperature ({self.low_temp})"
            )
        if not self.condition or not self.condition.strip():
            raise ValueError("Condition cannot be empty")
        if not 0 <= self.precipitation_chance <= 100:
            raise ValueError(
                f"Precipitation chance must be between 0 and 100, "
                f"got {self.precipitation_chance}"
            )


@dataclass
class Forecast:
    """Represents a weather forecast for a location.

    Attributes:
        location: The location this forecast is for.
        daily_forecasts: List of daily forecast entries.
        generated_at: When this forecast was generated.
    """
    location: Location
    daily_forecasts: List[DailyForecast] = field(default_factory=list)
    generated_at: Optional[datetime] = None

    def __post_init__(self) -> None:
        """Validate forecast data after initialization."""
        if not isinstance(self.location, Location):
            raise TypeError(f"Location must be a Location object, got {type(self.location)}")
        if not isinstance(self.daily_forecasts, list):
            raise TypeError(f"daily_forecasts must be a list, got {type(self.daily_forecasts)}")
        for i, forecast in enumerate(self.daily_forecasts):
            if not isinstance(forecast, DailyForecast):
                raise TypeError(
                    f"daily_forecasts[{i}] must be a DailyForecast object, "
                    f"got {type(forecast)}"
                )
        if self.generated_at is None:
            object.__setattr__(self, 'generated_at', datetime.now())
