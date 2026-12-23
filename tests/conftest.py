"""Unit tests run in English with the light theme and an isolated settings file, whatever the machine's setup is."""
import pytest

from app import i18n, theme


@pytest.fixture(autouse=True)
def _english(monkeypatch, tmp_path):
    monkeypatch.setenv("COOL68_LANG", "en")
    monkeypatch.setenv("COOL68_THEME", "light")
    monkeypatch.setattr(i18n, "SETTINGS_PATH", tmp_path / "settings.json")
    i18n.set_language("en")
    theme.set_mode("light")
    yield
    i18n.set_language("en")
    theme.set_mode("light")
