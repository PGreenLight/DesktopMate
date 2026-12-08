import json
from pathlib import Path

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
custom_assets = ROOT / "custom-assets"

CONFIG_DIR = Path.home() / ".config" / "desktop-mate"
CONFIG_FILE = CONFIG_DIR / "settings.json"

COMPANION = "gaurdian"
COMPANIONS = ["cat", "dog", "alien", "robot", "guardian"]
custom_companions = ["test", "placeholder"]

SPRITE_SIZE = 32
SCALE = 4
TICK_MS = 100

FALL_MS = 450
REACT_MS = 2500
BUBBLE_MS = 5000
TALK_COOLDOWN_S = 8
LAUNCH_COOLDOWN_S = 30

POLL_MS = 3000
SPOTIFY_PROC = "spotify"
CPU_THRESHOLD = 90
NIGHT_START = 23
NIGHT_END = 5

ALLOW_WANDER = True
ALLOW_SLEEP = True
SLEEP_IDLE_S = 60


def get_spritesheet(name=None, is_custom=False):
    comp = str(name or COMPANION).lower()
    if is_custom is None:
        path = ASSETS / f"spritesheet_{comp}.png"
    else:
        path = custom_assets / f"spritesheet_{comp}.png"

    if path.exists():
        return path

    return ASSETS / f"spritesheet_{comp}.png"


def _load_user_settings():
    if not CONFIG_FILE.exists():
        return

    try:
        data = json.loads(CONFIG_FILE.read_text())
    except (json.JSONDecodeError, OSError):
        return

    settings = globals()

    for key, value in data.items():
        name = key.upper()

        if name in settings and not name.startswith("_") and name.isupper():
            settings[name] = value


def save_user_settings(settings_dict):
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)

    existing = {}

    if CONFIG_FILE.exists():
        try:
            existing = json.loads(CONFIG_FILE.read_text())
        except (json.JSONDecodeError, OSError):
            existing = {}

    existing.update(settings_dict)
    CONFIG_FILE.write_text(json.dumps(existing, indent=2))


_load_user_settings()

SPRITESHEET = get_spritesheet(COMPANION) if COMPANION in COMPANIONS else get_spritesheet(COMPANION, is_custom=True)
DISPLAY_SIZE = SPRITE_SIZE * SCALE