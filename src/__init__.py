# Weather Data Processor
"""Core data processing library for weather data."""

__version__ = "0.1.0"

from .integration import (
    integrate,
    IntegrationManager,
    IntegrationConfig,
    IntegrationResult,
    IntegrationError,
)
from . import api
from . import ui

__all__ = [
    "integrate",
    "IntegrationManager",
    "IntegrationConfig",
    "IntegrationResult",
    "IntegrationError",
    "api",
    "ui",
]
