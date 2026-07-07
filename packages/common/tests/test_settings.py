import logging

import pytest

from myproj.common import BaseAppSettings, configure_logging, get_logger


def test_defaults() -> None:
    settings = BaseAppSettings()
    assert settings.env == "local"
    assert settings.log_level == "INFO"
    assert settings.service_name == "myproj"


def test_env_override(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ENV", "production")
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")
    settings = BaseAppSettings()
    assert settings.env == "production"
    assert settings.log_level == "DEBUG"


def test_configure_logging_sets_level() -> None:
    configure_logging("WARNING")
    assert logging.getLogger().level == logging.WARNING
    assert get_logger("myproj.test").name == "myproj.test"
