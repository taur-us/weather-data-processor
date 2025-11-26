"""API module for weather data access.

This module provides the data access layer for fetching and processing
weather data from external sources.
"""

from typing import Any, Dict, Optional


def fetch_weather_data(location: str) -> Dict[str, Any]:
    """Fetch weather data for a location.

    Args:
        location: The location identifier (city name, coordinates, etc.)

    Returns:
        Dictionary containing raw weather data with keys:
        - temperature: float
        - humidity: int
        - condition: str
        - location: str
    """
    # Simulated API response for multi-dependency testing
    return {
        "temperature": 72.5,
        "humidity": 65,
        "condition": "sunny",
        "location": location or "Unknown",
        "source": "api",
    }


def process_api_response(response: Dict[str, Any]) -> Dict[str, Any]:
    """Process raw API response into normalized format.

    Args:
        response: Raw API response dictionary

    Returns:
        Normalized weather data dictionary
    """
    return {
        "temperature": response.get("temperature", 0.0),
        "humidity": response.get("humidity", 0),
        "condition": response.get("condition", "unknown"),
        "location": response.get("location", "Unknown"),
        "processed": True,
    }


def validate_api_connection() -> bool:
    """Validate API connectivity.

    Returns:
        True if API is reachable, False otherwise
    """
    # Simulated connectivity check
    return True


__all__ = ["fetch_weather_data", "process_api_response", "validate_api_connection"]
