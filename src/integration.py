"""Integration module combining API and UI components.

This module provides a unified interface for weather data processing operations,
combining data fetching (API) with display formatting (UI) capabilities.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

# API reference (multi-dependency resolution)
from . import api

# UI reference (multi-dependency resolution)
from . import ui


class IntegrationError(Exception):
    """Base exception for integration errors."""

    pass


class APIConnectionError(IntegrationError):
    """Raised when API connection fails."""

    pass


class UIRenderError(IntegrationError):
    """Raised when UI rendering fails."""

    pass


class ValidationError(IntegrationError):
    """Raised when input validation fails."""

    pass


class DependencyError(IntegrationError):
    """Raised when dependency resolution fails."""

    pass


@dataclass
class IntegrationConfig:
    """Configuration for the integration module."""

    api_enabled: bool = True
    ui_enabled: bool = True
    debug_mode: bool = False
    timeout: int = 30
    retry_count: int = 3


@dataclass
class IntegrationResult:
    """Result from integration processing."""

    success: bool
    data: Dict[str, Any]
    api_response: Optional[Any] = None
    ui_output: Optional[str] = None
    errors: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


class IntegrationManager:
    """Manages integration between API and UI components."""

    def __init__(self, config: Optional[IntegrationConfig] = None):
        """Initialize the integration manager.

        Args:
            config: Optional configuration for the integration manager
        """
        self.config = config or IntegrationConfig()
        self._api_client = None
        self._ui_renderer = None
        self._initialized = False

    def initialize(self) -> None:
        """Initialize API and UI components."""
        if self.config.api_enabled:
            # Validate API is available
            if not api.validate_api_connection():
                raise APIConnectionError("Failed to connect to API")
        self._initialized = True

    def process(self, data: Dict[str, Any]) -> IntegrationResult:
        """Process data through API and UI layers.

        Args:
            data: Input data containing 'location' key

        Returns:
            IntegrationResult with processed data
        """
        if not self._initialized:
            self.initialize()

        errors: List[str] = []
        result_data: Dict[str, Any] = {}
        api_response = None
        ui_output = None

        # API processing
        if self.config.api_enabled:
            try:
                location = data.get("location", "")
                api_response = api.fetch_weather_data(location)
                result_data["weather"] = api.process_api_response(api_response)
            except Exception as e:
                errors.append(f"API error: {str(e)}")
                if self.config.debug_mode:
                    raise APIConnectionError(f"API processing failed: {e}")

        # UI processing
        if self.config.ui_enabled and result_data.get("weather"):
            try:
                ui_output = ui.render_weather_display(result_data["weather"])
                result_data["display"] = ui_output
            except Exception as e:
                errors.append(f"UI error: {str(e)}")
                if self.config.debug_mode:
                    raise UIRenderError(f"UI rendering failed: {e}")

        return IntegrationResult(
            success=len(errors) == 0,
            data=result_data,
            api_response=api_response,
            ui_output=ui_output,
            errors=errors,
            metadata={
                "api_enabled": self.config.api_enabled,
                "ui_enabled": self.config.ui_enabled,
            },
        )


def integrate(
    data: Dict[str, Any], config: Optional[IntegrationConfig] = None
) -> IntegrationResult:
    """Main integration function combining API and UI processing.

    This is the primary entry point for the integration module, providing
    a simple interface to fetch weather data and render it for display.

    Args:
        data: Input data dictionary containing:
            - location (str): Weather location identifier
            - options (dict): Optional processing options
        config: Optional integration configuration

    Returns:
        IntegrationResult containing:
            - success: Whether the operation succeeded
            - data: Processed weather data
            - api_response: Raw API response
            - ui_output: Rendered UI string
            - errors: List of any errors encountered

    Raises:
        ValidationError: When input data is invalid (empty)
        IntegrationError: When integration fails unexpectedly

    Example:
        >>> result = integrate({'location': 'NYC'})
        >>> print(result.data)
        {'weather': {...}, 'display': '...'}
    """
    if not data:
        raise ValidationError("Input data cannot be empty")

    manager = IntegrationManager(config)
    return manager.process(data)


__all__ = [
    "integrate",
    "IntegrationManager",
    "IntegrationConfig",
    "IntegrationResult",
    "IntegrationError",
    "APIConnectionError",
    "UIRenderError",
    "ValidationError",
    "DependencyError",
]
