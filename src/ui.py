"""UI module for weather data display.

This module provides display and formatting utilities for rendering
weather data in user interfaces.
"""

from typing import Any, Dict


def format_temperature(temp: float, unit: str = "F") -> str:
    """Format temperature value for display.

    Args:
        temp: Temperature value
        unit: Temperature unit ('F' for Fahrenheit, 'C' for Celsius)

    Returns:
        Formatted temperature string (e.g., "72.5°F")
    """
    return f"{temp:.1f}°{unit}"


def format_humidity(humidity: int) -> str:
    """Format humidity percentage for display.

    Args:
        humidity: Humidity percentage (0-100)

    Returns:
        Formatted humidity string (e.g., "65%")
    """
    return f"{humidity}%"


def get_condition_icon(condition: str) -> str:
    """Get display icon for weather condition.

    Args:
        condition: Weather condition string

    Returns:
        Unicode icon representing the condition
    """
    icons = {
        "sunny": "☀️",
        "cloudy": "☁️",
        "rainy": "🌧️",
        "snowy": "❄️",
        "stormy": "⛈️",
        "windy": "💨",
        "foggy": "🌫️",
    }
    return icons.get(condition.lower(), "🌡️")


def render_weather_display(data: Dict[str, Any]) -> str:
    """Render complete weather display.

    Args:
        data: Weather data dictionary with temperature, humidity, condition

    Returns:
        Formatted multi-line string for display
    """
    temp = data.get("temperature", 0.0)
    humidity = data.get("humidity", 0)
    condition = data.get("condition", "unknown")
    location = data.get("location", "Unknown")

    icon = get_condition_icon(condition)
    temp_str = format_temperature(temp)
    humidity_str = format_humidity(humidity)

    return f"{icon} {location}: {temp_str}, {humidity_str} humidity, {condition}"


__all__ = [
    "format_temperature",
    "format_humidity",
    "get_condition_icon",
    "render_weather_display",
]
