"""Tests for weather data models."""

import pytest
from datetime import datetime
from src.models import Location, WeatherData, DailyForecast, Forecast


class TestLocation:
    """Tests for the Location dataclass."""

    def test_valid_location(self):
        """Test creating a valid location."""
        loc = Location(city="New York", country="US", lat=40.7128, lon=-74.0060)
        assert loc.city == "New York"
        assert loc.country == "US"
        assert loc.lat == 40.7128
        assert loc.lon == -74.0060

    def test_location_at_boundaries(self):
        """Test locations at coordinate boundaries."""
        # North Pole
        loc1 = Location(city="North Pole", country="XX", lat=90.0, lon=0.0)
        assert loc1.lat == 90.0

        # South Pole
        loc2 = Location(city="South Pole", country="XX", lat=-90.0, lon=0.0)
        assert loc2.lat == -90.0

        # Date line
        loc3 = Location(city="East", country="XX", lat=0.0, lon=180.0)
        assert loc3.lon == 180.0

        loc4 = Location(city="West", country="XX", lat=0.0, lon=-180.0)
        assert loc4.lon == -180.0

    def test_empty_city_raises_error(self):
        """Test that empty city name raises ValueError."""
        with pytest.raises(ValueError, match="City name cannot be empty"):
            Location(city="", country="US", lat=40.0, lon=-74.0)

        with pytest.raises(ValueError, match="City name cannot be empty"):
            Location(city="   ", country="US", lat=40.0, lon=-74.0)

    def test_empty_country_raises_error(self):
        """Test that empty country raises ValueError."""
        with pytest.raises(ValueError, match="Country cannot be empty"):
            Location(city="New York", country="", lat=40.0, lon=-74.0)

    def test_invalid_latitude_raises_error(self):
        """Test that invalid latitude raises ValueError."""
        with pytest.raises(ValueError, match="Latitude must be between"):
            Location(city="Test", country="XX", lat=91.0, lon=0.0)

        with pytest.raises(ValueError, match="Latitude must be between"):
            Location(city="Test", country="XX", lat=-91.0, lon=0.0)

    def test_invalid_longitude_raises_error(self):
        """Test that invalid longitude raises ValueError."""
        with pytest.raises(ValueError, match="Longitude must be between"):
            Location(city="Test", country="XX", lat=0.0, lon=181.0)

        with pytest.raises(ValueError, match="Longitude must be between"):
            Location(city="Test", country="XX", lat=0.0, lon=-181.0)


class TestWeatherData:
    """Tests for the WeatherData dataclass."""

    def test_valid_weather_data(self):
        """Test creating valid weather data."""
        ts = datetime.now()
        weather = WeatherData(
            temperature=25.5,
            humidity=65.0,
            condition="sunny",
            wind_speed=5.5,
            timestamp=ts
        )
        assert weather.temperature == 25.5
        assert weather.humidity == 65.0
        assert weather.condition == "sunny"
        assert weather.wind_speed == 5.5
        assert weather.timestamp == ts

    def test_extreme_temperatures(self):
        """Test weather data with extreme temperatures."""
        ts = datetime.now()
        # Very cold
        cold = WeatherData(
            temperature=-50.0,
            humidity=30.0,
            condition="cold",
            wind_speed=0.0,
            timestamp=ts
        )
        assert cold.temperature == -50.0

        # Very hot
        hot = WeatherData(
            temperature=55.0,
            humidity=10.0,
            condition="hot",
            wind_speed=2.0,
            timestamp=ts
        )
        assert hot.temperature == 55.0

    def test_humidity_boundaries(self):
        """Test humidity at boundaries."""
        ts = datetime.now()
        # 0% humidity
        dry = WeatherData(
            temperature=20.0,
            humidity=0.0,
            condition="dry",
            wind_speed=1.0,
            timestamp=ts
        )
        assert dry.humidity == 0.0

        # 100% humidity
        humid = WeatherData(
            temperature=20.0,
            humidity=100.0,
            condition="foggy",
            wind_speed=1.0,
            timestamp=ts
        )
        assert humid.humidity == 100.0

    def test_invalid_humidity_raises_error(self):
        """Test that invalid humidity raises ValueError."""
        ts = datetime.now()
        with pytest.raises(ValueError, match="Humidity must be between"):
            WeatherData(
                temperature=20.0,
                humidity=-1.0,
                condition="test",
                wind_speed=1.0,
                timestamp=ts
            )

        with pytest.raises(ValueError, match="Humidity must be between"):
            WeatherData(
                temperature=20.0,
                humidity=101.0,
                condition="test",
                wind_speed=1.0,
                timestamp=ts
            )

    def test_empty_condition_raises_error(self):
        """Test that empty condition raises ValueError."""
        ts = datetime.now()
        with pytest.raises(ValueError, match="Condition cannot be empty"):
            WeatherData(
                temperature=20.0,
                humidity=50.0,
                condition="",
                wind_speed=1.0,
                timestamp=ts
            )

    def test_negative_wind_speed_raises_error(self):
        """Test that negative wind speed raises ValueError."""
        ts = datetime.now()
        with pytest.raises(ValueError, match="Wind speed cannot be negative"):
            WeatherData(
                temperature=20.0,
                humidity=50.0,
                condition="windy",
                wind_speed=-5.0,
                timestamp=ts
            )

    def test_invalid_timestamp_raises_error(self):
        """Test that non-datetime timestamp raises TypeError."""
        with pytest.raises(TypeError, match="Timestamp must be a datetime"):
            WeatherData(
                temperature=20.0,
                humidity=50.0,
                condition="test",
                wind_speed=1.0,
                timestamp="2024-01-01"  # type: ignore
            )


class TestDailyForecast:
    """Tests for the DailyForecast dataclass."""

    def test_valid_daily_forecast(self):
        """Test creating a valid daily forecast."""
        date = datetime(2024, 1, 15)
        forecast = DailyForecast(
            date=date,
            high_temp=25.0,
            low_temp=15.0,
            condition="partly cloudy",
            precipitation_chance=30.0
        )
        assert forecast.date == date
        assert forecast.high_temp == 25.0
        assert forecast.low_temp == 15.0
        assert forecast.condition == "partly cloudy"
        assert forecast.precipitation_chance == 30.0

    def test_default_precipitation_chance(self):
        """Test that precipitation chance defaults to 0."""
        forecast = DailyForecast(
            date=datetime(2024, 1, 15),
            high_temp=25.0,
            low_temp=15.0,
            condition="sunny"
        )
        assert forecast.precipitation_chance == 0.0

    def test_equal_high_low_temps(self):
        """Test forecast where high equals low temperature."""
        forecast = DailyForecast(
            date=datetime(2024, 1, 15),
            high_temp=20.0,
            low_temp=20.0,
            condition="stable"
        )
        assert forecast.high_temp == forecast.low_temp

    def test_high_less_than_low_raises_error(self):
        """Test that high temp less than low temp raises ValueError."""
        with pytest.raises(ValueError, match="High temperature.*cannot be less than"):
            DailyForecast(
                date=datetime(2024, 1, 15),
                high_temp=10.0,
                low_temp=20.0,
                condition="invalid"
            )

    def test_empty_condition_raises_error(self):
        """Test that empty condition raises ValueError."""
        with pytest.raises(ValueError, match="Condition cannot be empty"):
            DailyForecast(
                date=datetime(2024, 1, 15),
                high_temp=25.0,
                low_temp=15.0,
                condition=""
            )

    def test_invalid_precipitation_chance_raises_error(self):
        """Test that invalid precipitation chance raises ValueError."""
        with pytest.raises(ValueError, match="Precipitation chance must be between"):
            DailyForecast(
                date=datetime(2024, 1, 15),
                high_temp=25.0,
                low_temp=15.0,
                condition="rainy",
                precipitation_chance=-10.0
            )

        with pytest.raises(ValueError, match="Precipitation chance must be between"):
            DailyForecast(
                date=datetime(2024, 1, 15),
                high_temp=25.0,
                low_temp=15.0,
                condition="rainy",
                precipitation_chance=110.0
            )


class TestForecast:
    """Tests for the Forecast dataclass."""

    def test_valid_forecast(self):
        """Test creating a valid forecast."""
        location = Location(city="London", country="UK", lat=51.5074, lon=-0.1278)
        daily = DailyForecast(
            date=datetime(2024, 1, 15),
            high_temp=10.0,
            low_temp=5.0,
            condition="rainy"
        )
        generated = datetime(2024, 1, 14, 12, 0, 0)

        forecast = Forecast(
            location=location,
            daily_forecasts=[daily],
            generated_at=generated
        )

        assert forecast.location == location
        assert len(forecast.daily_forecasts) == 1
        assert forecast.daily_forecasts[0] == daily
        assert forecast.generated_at == generated

    def test_empty_daily_forecasts(self):
        """Test forecast with no daily forecasts."""
        location = Location(city="London", country="UK", lat=51.5074, lon=-0.1278)
        forecast = Forecast(location=location)

        assert forecast.location == location
        assert forecast.daily_forecasts == []
        assert forecast.generated_at is not None  # Should be auto-set

    def test_auto_generated_at_timestamp(self):
        """Test that generated_at is auto-set when not provided."""
        location = Location(city="Tokyo", country="JP", lat=35.6762, lon=139.6503)
        before = datetime.now()
        forecast = Forecast(location=location)
        after = datetime.now()

        assert forecast.generated_at is not None
        assert before <= forecast.generated_at <= after

    def test_multiple_daily_forecasts(self):
        """Test forecast with multiple daily forecasts."""
        location = Location(city="Paris", country="FR", lat=48.8566, lon=2.3522)
        dailies = [
            DailyForecast(
                date=datetime(2024, 1, 15),
                high_temp=8.0,
                low_temp=3.0,
                condition="cloudy"
            ),
            DailyForecast(
                date=datetime(2024, 1, 16),
                high_temp=10.0,
                low_temp=5.0,
                condition="sunny"
            ),
            DailyForecast(
                date=datetime(2024, 1, 17),
                high_temp=7.0,
                low_temp=2.0,
                condition="rainy",
                precipitation_chance=80.0
            ),
        ]

        forecast = Forecast(location=location, daily_forecasts=dailies)

        assert len(forecast.daily_forecasts) == 3
        assert forecast.daily_forecasts[2].precipitation_chance == 80.0

    def test_invalid_location_type_raises_error(self):
        """Test that non-Location location raises TypeError."""
        with pytest.raises(TypeError, match="Location must be a Location object"):
            Forecast(location="London, UK")  # type: ignore

    def test_invalid_daily_forecasts_type_raises_error(self):
        """Test that non-list daily_forecasts raises TypeError."""
        location = Location(city="Berlin", country="DE", lat=52.5200, lon=13.4050)
        with pytest.raises(TypeError, match="daily_forecasts must be a list"):
            Forecast(location=location, daily_forecasts="not a list")  # type: ignore

    def test_invalid_daily_forecast_item_raises_error(self):
        """Test that non-DailyForecast items raise TypeError."""
        location = Location(city="Madrid", country="ES", lat=40.4168, lon=-3.7038)
        with pytest.raises(TypeError, match="daily_forecasts\\[0\\] must be a DailyForecast"):
            Forecast(location=location, daily_forecasts=[{"temp": 20}])  # type: ignore
