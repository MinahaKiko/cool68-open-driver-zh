"""Colours, fonts, light/dark theme mode and the global stylesheet."""
import json
import os
import sys
from pathlib import Path

from PySide6.QtGui import QColor, QFont, QFontDatabase, QPalette

DEFAULT_MODE = "light"
THEME_NAMES = {"light": "Light", "dark": "Dark"}        # translated in the UI (see i18n.tr)

# The dark palette is the original look; the light one is white cards on a soft white canvas with dark ink.
DARK = dict(
    BG="#0a0c11", SIDEBAR="#0d1016", CARD="#141824", CARD_HI="#1a2030", BORDER="#242b3d",
    TEXT="#e8ebf4", MUTED="#8a93aa",
    ACCENT="#8b5cf6", ACCENT2="#22d3ee", GOOD="#3ddc97", BAD="#ff5d73", WARN="#ffb84d",
    PINK="#ff4fa3", ORANGE="#ff9f43", BLUE="#4f8cff",
    BTN_HOVER="#1f2640", BTN_PRESSED="#262e4d", DISABLED="#5b6379", DANGER_BORDER="#5a2a36",
    ACCENT_HOVER1="#a078ff", ACCENT_HOVER2="#6fa4ff",
    CHECK_TEXT="#ffffff",
    PILL_GRAD="stop:0 rgba(139,92,246,190), stop:1 rgba(34,211,238,140)",
    TILE_CHECKED_BG="#1a2740", TILE_CHECKED_TEXT="#ffffff",
    CHIP_CHECKED_BG="qlineargradient(x1:0,y1:0,x2:1,y2:1, stop:0 rgba(139,92,246,200), stop:1 rgba(34,211,238,150))",
    SLIDER_GROOVE="#232a3b", SLIDER_HANDLE="#ffffff", SCROLL_HANDLE="#2b3350",
    LIST_SEL_BG="rgba(139,92,246,110)", LIST_SEL_TEXT="#ffffff",
    TOAST_BG="#10141f",
    NAV_HOVER="#151a28", NAV_TOP_ALPHA=95, NAV_BOTTOM_ALPHA=22, NAV_TEXT="#ffffff",
    GLOW_ALPHA=(70, 52), CARD_GLOW_ALPHA=26,
    KEY_TOP="#2c3248", KEY_BOTTOM="#1a1f30", KEY_HOVER_TOP="#373f5a", KEY_HOVER_BOTTOM="#21273d",
    KEY_EDGE="#0a0c11", KEY_INK="#e8ebf4", KEY_FILL_MIX=(0.55, 0.40), TINT_MIX=(0.30, 0.20),
    TINT_SPACE="#3a4666", SOLID_SEL="#ffffff", LIVE_BAR=(10, 12, 20, 150),
    TOGGLE_OFF="#2a3148", WHEEL_MASK=(10, 12, 17, 200), SWATCH_BORDER="#2b3350",
    GAUGE_TRACK="#2b3350", GAUGE_TICK="#5a6486", GAUGE_GLOW_ALPHA=55,
)

LIGHT = dict(
    BG="#f4f6fb", SIDEBAR="#ffffff", CARD="#ffffff", CARD_HI="#f1f4fa", BORDER="#dbe1ec",
    TEXT="#0f1220", MUTED="#5a6378",
    ACCENT="#7c3aed", ACCENT2="#0e7490", GOOD="#0f8a5f", BAD="#dc2646", WARN="#b45309",
    PINK="#d12a80", ORANGE="#d9530f", BLUE="#2563eb",
    BTN_HOVER="#e9eef9", BTN_PRESSED="#dde5f3", DISABLED="#9aa3b5", DANGER_BORDER="#efb3bf",
    ACCENT_HOVER1="#6d28d9", ACCENT_HOVER2="#1d4ed8",
    CHECK_TEXT="#ffffff",
    PILL_GRAD="stop:0 rgba(124,58,237,235), stop:1 rgba(14,116,144,220)",
    TILE_CHECKED_BG="#e4f2f7", TILE_CHECKED_TEXT="#0f1220",
    CHIP_CHECKED_BG="qlineargradient(x1:0,y1:0,x2:1,y2:1, stop:0 rgba(124,58,237,235), stop:1 rgba(14,116,144,220))",
    SLIDER_GROOVE="#d8deea", SLIDER_HANDLE="#ffffff", SCROLL_HANDLE="#c1c9da",
    LIST_SEL_BG="rgba(124,58,237,40)", LIST_SEL_TEXT="#0f1220",
    TOAST_BG="#ffffff",
    NAV_HOVER="#eef1f8", NAV_TOP_ALPHA=34, NAV_BOTTOM_ALPHA=12, NAV_TEXT="#0f1220",
    GLOW_ALPHA=(26, 18), CARD_GLOW_ALPHA=10,
    KEY_TOP="#ffffff", KEY_BOTTOM="#e6eaf2", KEY_HOVER_TOP="#f5f8ff", KEY_HOVER_BOTTOM="#d5ddeb",
    KEY_EDGE="#c3cbdb", KEY_INK="#0f1220", KEY_FILL_MIX=(0.78, 0.62), TINT_MIX=(0.26, 0.16),
    TINT_SPACE="#94a3b8", SOLID_SEL="#0f1220", LIVE_BAR=(15, 23, 42, 120),
    TOGGLE_OFF="#c5ccda", WHEEL_MASK=(244, 246, 251, 225), SWATCH_BORDER="#cfd6e4",
    GAUGE_TRACK="#cbd3e3", GAUGE_TICK="#8a93a8", GAUGE_GLOW_ALPHA=26,
)

DARK_PAGE_COLORS = {
    "Dashboard": ("#8b5cf6", "#22d3ee"),
    "Keymap": ("#4f8cff", "#22d3ee"),
    "Lighting": ("#ff4fa3", "#8b5cf6"),
    "Performance": ("#ff9f43", "#ff4f6d"),
    "Macros": ("#3ddc97", "#22d3ee"),
    "Advanced keys": ("#22d3ee", "#8b5cf6"),
    "Settings": ("#9fb0d6", "#4f8cff"),
}

# Slightly deeper shades so the gradient titles, nav icons and card edges stay crisp on white.
LIGHT_PAGE_COLORS = {
    "Dashboard": ("#6d28d9", "#0e7490"),
    "Keymap": ("#1d4ed8", "#0e7490"),
    "Lighting": ("#be185d", "#6d28d9"),
    "Performance": ("#c2410c", "#be123c"),
    "Macros": ("#047857", "#0e7490"),
    "Advanced keys": ("#0e7490", "#6d28d9"),
    "Settings": ("#475569", "#1d4ed8"),
}

# Active palette values (module globals are refreshed by set_mode()).
BG = SIDEBAR = CARD = CARD_HI = BORDER = TEXT = MUTED = ""
ACCENT = ACCENT2 = GOOD = BAD = WARN = PINK = ORANGE = BLUE = ""
PAGE_COLORS = dict(DARK_PAGE_COLORS)
_mode = DEFAULT_MODE

BODY_FONT = "Poppins"
HEAD_FONT = "Rajdhani"


def load_fonts():
    """Register the bundled fonts (falls back to Segoe UI if they are missing)."""
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).parent.parent)) / "app" / "fonts"
    for f in sorted(base.glob("*.ttf")):
        QFontDatabase.addApplicationFont(str(f))


ICON_FONT = "Segoe Fluent Icons"


CJK_FALLBACK = "Microsoft YaHei UI"     # the bundled Poppins / Rajdhani fonts have no Chinese glyphs


def _families(preferred, *fallback):
    fams = set(QFontDatabase.families())
    out = [f for f in (preferred, CJK_FALLBACK, *fallback) if f in fams]
    return out or ["Arial"]


def ui_font(size=10, weight=QFont.Normal):
    f = QFont()
    f.setFamilies(_families(BODY_FONT, "Segoe UI Variable Text", "Segoe UI"))
    f.setPointSize(size)
    f.setWeight(weight)
    return f


def head_font(size=16, weight=QFont.Bold):
    f = QFont()
    f.setFamilies(_families(HEAD_FONT, "Bahnschrift", "Segoe UI"))
    f.setPointSize(size)
    f.setWeight(weight)
    return f


def icon_font(size=14):
    return QFont(ICON_FONT, size)


def mix(a, b, t):
    """Blend colour a towards b by t (0..1)."""
    a, b = QColor(a), QColor(b)
    return QColor(round(a.red() + (b.red() - a.red()) * t), round(a.green() + (b.green() - a.green()) * t),
                  round(a.blue() + (b.blue() - a.blue()) * t))


# ----- theme mode (light / dark)
def normalise_mode(mode):
    """Accept the names we use in settings, the command line and the environment; None if unknown."""
    value = (mode or "").strip().lower()
    if value in ("light", "day", "white"):
        return "light"
    if value in ("dark", "night", "black"):
        return "dark"
    return None


def _settings_path():
    from . import i18n                     # shares the settings file with the language choice
    return i18n.SETTINGS_PATH


def saved_mode():
    """The theme saved from the Settings page / sidebar, or None if nothing valid is stored."""
    try:
        data = json.loads(_settings_path().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return normalise_mode(data.get("theme")) if isinstance(data, dict) else None


def save_mode(mode):
    """Remember the theme choice for the next launch, keeping the other settings intact."""
    mode = normalise_mode(mode) or DEFAULT_MODE
    path = _settings_path()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            data = {}
    except (OSError, ValueError):
        data = {}
    data["theme"] = mode
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, indent=1), encoding="utf-8")
    except OSError:
        pass
    return mode


def mode_from_argv(argv):
    """The theme given with --theme MODE or --theme=MODE on the command line, or None."""
    for i, arg in enumerate(argv):
        if arg == "--theme" and i + 1 < len(argv):
            return argv[i + 1]
        if arg.startswith("--theme="):
            return arg.split("=", 1)[1]
    return None


def detect_mode(argv=()):
    """The theme to start in: --theme, then COOL68_THEME, then the saved choice, then light."""
    return (normalise_mode(mode_from_argv(argv)) or normalise_mode(os.environ.get("COOL68_THEME"))
            or saved_mode() or DEFAULT_MODE)


def get_mode():
    return _mode


def set_mode(mode):
    """Activate the light or dark palette (the module colour globals are updated in place)."""
    global _mode, PAGE_COLORS
    _mode = normalise_mode(mode) or DEFAULT_MODE
    palette = DARK if _mode == "dark" else LIGHT
    globals().update(palette)
    PAGE_COLORS = dict(DARK_PAGE_COLORS if _mode == "dark" else LIGHT_PAGE_COLORS)
    return _mode


def toggle_mode():
    return set_mode("dark" if _mode == "light" else "light")


set_mode(DEFAULT_MODE)


def is_dark():
    return _mode == "dark"


def palette():
    """A QPalette for Qt's own widgets (dialogs, menus, combo popups) matching the active theme."""
    pal = QPalette()
    pal.setColor(QPalette.Window, QColor(CARD))
    pal.setColor(QPalette.WindowText, QColor(TEXT))
    pal.setColor(QPalette.Base, QColor(CARD_HI))
    pal.setColor(QPalette.AlternateBase, QColor(CARD))
    pal.setColor(QPalette.Text, QColor(TEXT))
    pal.setColor(QPalette.Button, QColor(CARD_HI))
    pal.setColor(QPalette.ButtonText, QColor(TEXT))
    pal.setColor(QPalette.BrightText, QColor("#ffffff"))
    pal.setColor(QPalette.ToolTipBase, QColor(CARD_HI))
    pal.setColor(QPalette.ToolTipText, QColor(TEXT))
    pal.setColor(QPalette.Highlight, QColor(ACCENT))
    pal.setColor(QPalette.HighlightedText, QColor("#ffffff"))
    pal.setColor(QPalette.PlaceholderText, QColor(MUTED))
    pal.setColor(QPalette.Link, QColor(ACCENT))
    for group in (QPalette.Disabled,):
        pal.setColor(group, QPalette.Text, QColor(DISABLED))
        pal.setColor(group, QPalette.ButtonText, QColor(DISABLED))
        pal.setColor(group, QPalette.WindowText, QColor(DISABLED))
    return pal


def stylesheet():
    return f"""
* {{ outline: 0; }}
QWidget {{ color: {TEXT}; font-family: '{BODY_FONT}','{CJK_FALLBACK}','Segoe UI'; font-size: 9pt; }}
QMainWindow, #root {{ background: {BG}; }}
QDialog, QMessageBox, QInputDialog {{ background: {CARD}; }}
QMessageBox QLabel {{ color: {TEXT}; }}
#sidebar {{ background: {SIDEBAR}; border-right: 1px solid {BORDER}; }}
#card {{ background: {CARD}; border: 1px solid {BORDER}; border-radius: 16px; }}
#cardInner {{ background: {CARD_HI}; border: 1px solid {BORDER}; border-radius: 12px; }}
QLabel {{ background: transparent; }}
QLabel#gtitle {{ font-family: '{HEAD_FONT}','{CJK_FALLBACK}'; font-size: 24pt; font-weight: 700; letter-spacing: 1px; }}
QLabel#h2 {{ font-family: '{HEAD_FONT}','{CJK_FALLBACK}'; font-size: 14pt; font-weight: 700; }}
QLabel#muted {{ color: {MUTED}; }}
QLabel#value {{ color: {ACCENT2}; font-weight: 600; }}
QLabel#brand {{ font-family: '{HEAD_FONT}','{CJK_FALLBACK}'; font-size: 20pt; font-weight: 700; letter-spacing: 2px; }}

QPushButton {{ background: {CARD_HI}; border: 1px solid {BORDER}; border-radius: 10px; padding: 5px 12px; }}
QPushButton:hover {{ border-color: {ACCENT}; background: {BTN_HOVER}; }}
QPushButton:pressed {{ background: {BTN_PRESSED}; }}
QPushButton:disabled {{ color: {DISABLED}; }}
QPushButton[accent="true"] {{ border: none; font-weight: 600; color: white;
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 {ACCENT}, stop:1 {BLUE}); }}
QPushButton[accent="true"]:hover {{ background: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 {ACCENT_HOVER1}, stop:1 {ACCENT_HOVER2}); }}
QPushButton[danger="true"] {{ border: 1px solid {DANGER_BORDER}; color: {BAD}; }}
QPushButton[pill="true"] {{ border-radius: 13px; padding: 4px 12px; background: transparent; border: 1px solid {BORDER}; color: {MUTED}; }}
QPushButton[pill="true"]:hover {{ color: {TEXT}; border-color: {ACCENT}; background: {BTN_HOVER}; }}
QPushButton[pill="true"]:checked {{ color: {CHECK_TEXT}; border: 1px solid {ACCENT};
    background: qlineargradient(x1:0,y1:0,x2:1,y2:1, {PILL_GRAD}); }}
QPushButton[tile="true"] {{ border-radius: 10px; padding: 5px 4px; text-align: center; background: {CARD_HI}; }}
QPushButton[tile="true"]:checked {{ border: 2px solid {ACCENT2}; background: {TILE_CHECKED_BG}; color: {TILE_CHECKED_TEXT}; font-weight: 600; }}
QPushButton[chip="true"] {{ border-radius: 8px; padding: 3px 9px; min-width: 26px; }}
QPushButton[chip="true"]:checked {{ border: 2px solid {ACCENT2}; color: {CHECK_TEXT}; font-weight: 600;
    background: {CHIP_CHECKED_BG}; }}

QComboBox, QLineEdit, QSpinBox, QDoubleSpinBox {{ background: {CARD_HI}; color: {TEXT}; border: 1px solid {BORDER}; border-radius: 9px;
    padding: 5px 8px; selection-background-color: {ACCENT}; selection-color: white; }}
QComboBox:hover, QLineEdit:hover, QSpinBox:hover, QDoubleSpinBox:hover {{ border-color: {ACCENT}; }}
QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {{ border-color: {ACCENT}; }}
QComboBox::drop-down {{ border: none; width: 22px; }}
QComboBox QAbstractItemView {{ background: {CARD}; color: {TEXT}; border: 1px solid {BORDER}; selection-background-color: {ACCENT}; selection-color: white; outline: 0; }}

QSlider::groove:horizontal {{ height: 6px; background: {SLIDER_GROOVE}; border-radius: 3px; }}
QSlider::sub-page:horizontal {{ border-radius: 3px;
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 {ACCENT}, stop:1 {ACCENT2}); }}
QSlider::handle:horizontal {{ width: 14px; height: 14px; margin: -5px 0; border-radius: 7px; background: {SLIDER_HANDLE}; border: 3px solid {ACCENT}; }}
QSlider::handle:horizontal:hover {{ border-color: {ACCENT2}; }}
QSlider::groove:vertical {{ width: 6px; background: {SLIDER_GROOVE}; border-radius: 3px; }}
QSlider::add-page:vertical {{ border-radius: 3px;
    background: qlineargradient(x1:0,y1:1,x2:0,y2:0, stop:0 {ACCENT}, stop:1 {ACCENT2}); }}
QSlider::handle:vertical {{ height: 14px; width: 14px; margin: 0 -5px; border-radius: 7px; background: {SLIDER_HANDLE}; border: 3px solid {ACCENT}; }}

QScrollArea {{ border: none; background: transparent; }}
QScrollBar:vertical {{ background: transparent; width: 10px; margin: 2px; }}
QScrollBar::handle:vertical {{ background: {SCROLL_HANDLE}; border-radius: 4px; min-height: 30px; }}
QScrollBar::add-line, QScrollBar::sub-line {{ height: 0; width: 0; }}
QScrollBar:horizontal {{ height: 10px; background: transparent; }}
QScrollBar::handle:horizontal {{ background: {SCROLL_HANDLE}; border-radius: 4px; }}
QToolTip {{ background: {CARD_HI}; color: {TEXT}; border: 1px solid {ACCENT}; padding: 6px; border-radius: 6px; }}
QListWidget {{ background: {CARD_HI}; color: {TEXT}; border: 1px solid {BORDER}; border-radius: 12px; padding: 4px; }}
QListWidget::item {{ padding: 8px 10px; border-radius: 8px; }}
QListWidget::item:selected {{ background: {LIST_SEL_BG}; color: {LIST_SEL_TEXT}; }}
QTableWidget {{ background: {CARD_HI}; color: {TEXT}; border: 1px solid {BORDER}; border-radius: 12px; gridline-color: {BORDER};
    selection-background-color: {ACCENT}; selection-color: white; }}
QHeaderView::section {{ background: {CARD}; border: none; padding: 5px 6px; color: {MUTED}; }}
QTableCornerButton::section {{ background: {CARD}; border: none; }}
QPlainTextEdit {{ background: {CARD_HI}; color: {TEXT}; border: 1px solid {BORDER}; border-radius: 12px; padding: 8px; }}
QMenu {{ background: {CARD}; color: {TEXT}; border: 1px solid {BORDER}; padding: 4px; }}
QMenu::item:selected {{ background: {ACCENT}; color: white; }}
"""
