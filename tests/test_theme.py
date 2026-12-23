"""Light/dark theme: palettes, persistence, startup detection and runtime switching."""
import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import QApplication

from app import i18n, theme


@pytest.fixture(scope="module")
def qapp():
    return QApplication.instance() or QApplication([])


def test_light_is_the_default_white_cards_with_dark_ink():
    assert theme.DEFAULT_MODE == "light"
    theme.set_mode("light")
    assert theme.get_mode() == "light" and not theme.is_dark()
    assert theme.CARD == theme.LIGHT["CARD"] == "#ffffff"
    assert theme.SIDEBAR == "#ffffff"
    assert theme.TEXT == theme.LIGHT["TEXT"]
    assert QColor(theme.BG).lightness() > 220          # white-ish canvas
    assert QColor(theme.TEXT).lightness() < 60         # near-black text
    assert theme.PAGE_COLORS == theme.LIGHT_PAGE_COLORS


def test_dark_mode_brings_back_the_original_palette():
    assert theme.set_mode("dark") == "dark"
    assert theme.is_dark()
    assert theme.BG == theme.DARK["BG"]
    assert theme.CARD == theme.DARK["CARD"]
    assert theme.TEXT == theme.DARK["TEXT"]
    assert theme.PAGE_COLORS == theme.DARK_PAGE_COLORS
    assert theme.set_mode("light") == "light"


def test_normalise_accepts_common_spellings():
    assert theme.normalise_mode("light") == "light"
    assert theme.normalise_mode("Day") == "light"
    assert theme.normalise_mode("white") == "light"
    assert theme.normalise_mode("dark") == "dark"
    assert theme.normalise_mode("NIGHT") == "dark"
    assert theme.normalise_mode("black") == "dark"
    assert theme.normalise_mode("neon") is None
    assert theme.normalise_mode("") is None
    assert theme.normalise_mode(None) is None


def test_both_palettes_define_the_same_colours():
    assert set(theme.LIGHT) == set(theme.DARK)
    assert set(theme.LIGHT_PAGE_COLORS) == set(theme.DARK_PAGE_COLORS)
    assert set(theme.LIGHT_PAGE_COLORS) == set(theme.PAGE_COLORS)     # hardware names stay untouched
    for name, value in theme.LIGHT.items():
        assert value is not None and value != "", name
        assert theme.DARK[name] is not None and theme.DARK[name] != "", name


def test_stylesheet_and_palette_follow_the_active_mode():
    theme.set_mode("light")
    light_css = theme.stylesheet()
    assert theme.BG in light_css and theme.TEXT in light_css and theme.CARD in light_css
    assert theme.DARK["BG"] not in light_css               # no hard-coded dark leftovers
    assert theme.palette().color(QPalette.Window).name() == QColor(theme.CARD).name()
    assert theme.palette().color(QPalette.WindowText).name() == QColor(theme.TEXT).name()

    theme.set_mode("dark")
    dark_css = theme.stylesheet()
    assert theme.BG in dark_css and theme.DARK["BG"] in dark_css
    assert theme.LIGHT["BG"] not in dark_css
    assert theme.palette().color(QPalette.Window).name() == QColor(theme.DARK["CARD"]).name()


def test_toggle_switches_between_light_and_dark():
    theme.set_mode("light")
    assert theme.toggle_mode() == "dark"
    assert theme.get_mode() == "dark"
    assert theme.toggle_mode() == "light"
    assert theme.get_mode() == "light"


def test_saved_mode_is_remembered_and_keeps_the_other_setting():
    assert theme.saved_mode() is None
    assert theme.save_mode("dark") == "dark"
    assert theme.saved_mode() == "dark"
    assert i18n.save_language("zh_CN") == "zh_CN"
    assert theme.save_mode("light") == "light"
    assert theme.saved_mode() == "light"
    assert i18n.saved_language() == "zh_CN"
    assert theme.save_mode("klingon") == "light"               # unknown names fall back to the default


def test_corrupt_or_unknown_settings_file_is_ignored():
    i18n.SETTINGS_PATH.parent.mkdir(parents=True, exist_ok=True)
    i18n.SETTINGS_PATH.write_text("not json", encoding="utf-8")
    assert theme.saved_mode() is None
    i18n.SETTINGS_PATH.write_text('{"theme": "neon"}', encoding="utf-8")
    assert theme.saved_mode() is None
    i18n.SETTINGS_PATH.write_text('{"theme": "night", "other": 1}', encoding="utf-8")
    assert theme.saved_mode() == "dark"


def test_detect_mode_precedence(monkeypatch):
    monkeypatch.setenv("COOL68_THEME", "dark")
    assert theme.detect_mode([]) == "dark"
    assert theme.detect_mode(["gui.py", "--theme", "light"]) == "light"
    assert theme.detect_mode(["gui.py", "--theme=light"]) == "light"
    assert theme.mode_from_argv(["gui.py", "--theme=dark"]) == "dark"
    assert theme.mode_from_argv(["gui.py"]) is None

    theme.save_mode("dark")
    monkeypatch.delenv("COOL68_THEME", raising=False)
    assert theme.detect_mode([]) == "dark"                     # saved choice when nothing overrides it
    assert theme.detect_mode(["gui.py", "--theme", "light"]) == "light"
    theme.save_mode("light")
    assert theme.detect_mode([]) == "light"
    monkeypatch.setenv("COOL68_THEME", "klingon")
    assert theme.detect_mode([]) == "light"                    # unknown values fall back to saved / default
    assert theme.detect_mode(["gui.py", "--theme", "klingon"]) == "light"


def test_chinese_labels_for_the_appearance_controls():
    i18n.set_language("zh_CN")
    assert i18n.tr("Appearance") == "外观"
    assert i18n.tr("Theme") == "主题"
    assert i18n.tr("Light") == "白天"
    assert i18n.tr("Dark") == "黑夜"
    assert i18n.tr(theme.THEME_NAMES["light"]) == "白天"
    assert i18n.tr(theme.THEME_NAMES["dark"]) == "黑夜"


def test_settings_theme_picker_asks_the_window_to_switch(qapp):
    from app.pages_b import SettingsPage

    class FakeCtx:
        def __init__(self):
            self.modes = []

        def set_theme(self, mode):
            self.modes.append(mode)

    ctx = FakeCtx()
    page = SettingsPage(ctx)
    assert page.theme_pick.buttons["light"].isChecked()
    assert page.theme_pick.buttons["dark"].text() == "Dark"
    page.theme_pick.changed.emit("dark")
    assert ctx.modes == ["dark"]
    page.set_theme("light")             # already light: no needless rebuild
    assert ctx.modes == ["dark"]


def test_main_window_switches_theme_in_place_and_remembers_it(qapp):
    from app.main import MainWindow

    w = MainWindow(auto_connect=False)
    try:
        w.go(6)
        assert theme.get_mode() == "light"
        w.set_theme("dark")
        assert theme.get_mode() == "dark"
        assert theme.saved_mode() == "dark"
        # the same page stays open, now with the dark palette applied
        assert w.page_index == w.stack.currentIndex() == 6
        assert w.pages[6].theme_pick.buttons["dark"].isChecked()
        assert w.theme_pick.buttons["dark"].isChecked()
        app = QApplication.instance()
        assert theme.DARK["BG"] in app.styleSheet()
        assert app.palette().color(QPalette.Window).name() == QColor(theme.DARK["CARD"]).name()

        w.set_theme("dark")             # already dark: no-op
        w.set_theme("light")
        assert theme.get_mode() == "light"
        assert theme.saved_mode() == "light"
        assert w.theme_pick.buttons["light"].isChecked()
        assert theme.LIGHT["BG"] in QApplication.instance().styleSheet()
    finally:
        w.close()
