"""Tests for the integration module.

This test suite validates:
1. Multi-dependency resolution (API + UI modules)
2. Integration function behavior
3. IntegrationManager class
4. Error handling
"""

import pytest

from src import api, ui
from src.integration import (
    IntegrationConfig,
    IntegrationManager,
    IntegrationResult,
    ValidationError,
    integrate,
)


class TestMultiDependencyResolution:
    """Test that the integration module correctly resolves dependencies."""

    def test_api_module_imported(self):
        """Verify API module is accessible from integration."""
        assert hasattr(api, "fetch_weather_data")
        assert hasattr(api, "process_api_response")
        assert hasattr(api, "validate_api_connection")

    def test_ui_module_imported(self):
        """Verify UI module is accessible from integration."""
        assert hasattr(ui, "format_temperature")
        assert hasattr(ui, "format_humidity")
        assert hasattr(ui, "render_weather_display")
        assert hasattr(ui, "get_condition_icon")

    def test_integration_references_both_modules(self):
        """Verify integration module references both API and UI."""
        from src import integration

        # Check that integration imports both modules
        assert "api" in dir(integration) or hasattr(integration, "api")
        assert "ui" in dir(integration) or hasattr(integration, "ui")


class TestAPIModule:
    """Test API module functionality."""

    def test_fetch_weather_data(self):
        """Test fetching weather data."""
        result = api.fetch_weather_data("NYC")
        assert isinstance(result, dict)
        assert "temperature" in result
        assert "humidity" in result
        assert "condition" in result
        assert result["location"] == "NYC"

    def test_fetch_weather_data_empty_location(self):
        """Test fetching with empty location."""
        result = api.fetch_weather_data("")
        assert result["location"] == "Unknown"

    def test_process_api_response(self):
        """Test processing API response."""
        raw_response = {
            "temperature": 72.5,
            "humidity": 65,
            "condition": "sunny",
            "location": "NYC",
        }
        result = api.process_api_response(raw_response)
        assert result["processed"] is True
        assert result["temperature"] == 72.5
        assert result["humidity"] == 65

    def test_validate_api_connection(self):
        """Test API connection validation."""
        assert api.validate_api_connection() is True


class TestUIModule:
    """Test UI module functionality."""

    def test_format_temperature_fahrenheit(self):
        """Test temperature formatting in Fahrenheit."""
        result = ui.format_temperature(72.5, "F")
        assert result == "72.5°F"

    def test_format_temperature_celsius(self):
        """Test temperature formatting in Celsius."""
        result = ui.format_temperature(22.5, "C")
        assert result == "22.5°C"

    def test_format_humidity(self):
        """Test humidity formatting."""
        result = ui.format_humidity(65)
        assert result == "65%"

    def test_get_condition_icon_known(self):
        """Test getting icon for known condition."""
        assert ui.get_condition_icon("sunny") == "☀️"
        assert ui.get_condition_icon("cloudy") == "☁️"
        assert ui.get_condition_icon("rainy") == "🌧️"

    def test_get_condition_icon_unknown(self):
        """Test getting icon for unknown condition."""
        result = ui.get_condition_icon("unknown_condition")
        assert result == "🌡️"

    def test_render_weather_display(self):
        """Test rendering full weather display."""
        data = {
            "temperature": 72.5,
            "humidity": 65,
            "condition": "sunny",
            "location": "NYC",
        }
        result = ui.render_weather_display(data)
        assert "NYC" in result
        assert "72.5°F" in result
        assert "65%" in result
        assert "sunny" in result


class TestIntegrationConfig:
    """Test IntegrationConfig dataclass."""

    def test_default_config(self):
        """Test default configuration values."""
        config = IntegrationConfig()
        assert config.api_enabled is True
        assert config.ui_enabled is True
        assert config.debug_mode is False
        assert config.timeout == 30
        assert config.retry_count == 3

    def test_custom_config(self):
        """Test custom configuration values."""
        config = IntegrationConfig(
            api_enabled=False, ui_enabled=True, debug_mode=True, timeout=60
        )
        assert config.api_enabled is False
        assert config.debug_mode is True
        assert config.timeout == 60


class TestIntegrationManager:
    """Test IntegrationManager class."""

    def test_manager_initialization(self):
        """Test manager initialization."""
        manager = IntegrationManager()
        assert manager.config is not None
        assert manager._initialized is False

    def test_manager_with_config(self):
        """Test manager with custom config."""
        config = IntegrationConfig(debug_mode=True)
        manager = IntegrationManager(config)
        assert manager.config.debug_mode is True

    def test_manager_initialize(self):
        """Test manager initialization method."""
        manager = IntegrationManager()
        manager.initialize()
        assert manager._initialized is True

    def test_manager_process(self):
        """Test manager process method."""
        manager = IntegrationManager()
        result = manager.process({"location": "NYC"})
        assert isinstance(result, IntegrationResult)
        assert result.success is True
        assert "weather" in result.data

    def test_manager_process_with_ui(self):
        """Test manager process includes UI output."""
        manager = IntegrationManager()
        result = manager.process({"location": "NYC"})
        assert result.ui_output is not None
        assert "NYC" in result.ui_output


class TestIntegrateFunction:
    """Test the main integrate() function."""

    def test_integrate_basic(self):
        """Test basic integration call."""
        result = integrate({"location": "NYC"})
        assert isinstance(result, IntegrationResult)
        assert result.success is True

    def test_integrate_returns_weather_data(self):
        """Test that integrate returns processed weather data."""
        result = integrate({"location": "Los Angeles"})
        assert "weather" in result.data
        assert result.data["weather"]["processed"] is True

    def test_integrate_returns_display(self):
        """Test that integrate returns UI display."""
        result = integrate({"location": "Chicago"})
        assert "display" in result.data
        assert "Chicago" in result.data["display"]

    def test_integrate_empty_data_raises(self):
        """Test that empty data raises ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            integrate({})
        assert "empty" in str(exc_info.value).lower()

    def test_integrate_none_data_raises(self):
        """Test that None data raises ValidationError."""
        with pytest.raises(ValidationError):
            integrate(None)

    def test_integrate_with_custom_config(self):
        """Test integrate with custom configuration."""
        config = IntegrationConfig(ui_enabled=False)
        result = integrate({"location": "NYC"}, config=config)
        assert result.success is True
        # UI should be disabled, so no display output
        assert result.ui_output is None

    def test_integrate_api_disabled(self):
        """Test integrate with API disabled."""
        config = IntegrationConfig(api_enabled=False)
        result = integrate({"location": "NYC"}, config=config)
        # Should succeed but with no weather data
        assert result.success is True

    def test_integrate_metadata(self):
        """Test that integrate returns proper metadata."""
        result = integrate({"location": "NYC"})
        assert "api_enabled" in result.metadata
        assert "ui_enabled" in result.metadata


class TestIntegrationResult:
    """Test IntegrationResult dataclass."""

    def test_result_creation(self):
        """Test creating an IntegrationResult."""
        result = IntegrationResult(
            success=True, data={"test": "data"}, api_response={"raw": "data"}
        )
        assert result.success is True
        assert result.data == {"test": "data"}
        assert result.errors == []

    def test_result_with_errors(self):
        """Test result with errors."""
        result = IntegrationResult(
            success=False, data={}, errors=["Error 1", "Error 2"]
        )
        assert result.success is False
        assert len(result.errors) == 2


class TestPackageExports:
    """Test that package exports are correct."""

    def test_integrate_exported_from_package(self):
        """Test that integrate is exported from main package."""
        from src import integrate as pkg_integrate

        assert callable(pkg_integrate)

    def test_integration_manager_exported(self):
        """Test that IntegrationManager is exported."""
        from src import IntegrationManager as pkg_manager

        assert pkg_manager is not None

    def test_config_exported(self):
        """Test that IntegrationConfig is exported."""
        from src import IntegrationConfig as pkg_config

        assert pkg_config is not None

    def test_api_module_exported(self):
        """Test that api module is exported."""
        from src import api as pkg_api

        assert pkg_api is not None
        assert hasattr(pkg_api, "fetch_weather_data")

    def test_ui_module_exported(self):
        """Test that ui module is exported."""
        from src import ui as pkg_ui

        assert pkg_ui is not None
        assert hasattr(pkg_ui, "render_weather_display")
