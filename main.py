import os
import sys

if (
    "QT_QPA_PLATFORM" not in os.environ
    and (
        os.environ.get("XDG_SESSION_TYPE") == "wayland"
        or "WAYLAND_DISPLAY" in os.environ
    )
):
    os.environ["QT_QPA_PLATFORM"] = "xcb"


from PyQt5.QtCore import qInstallMessageHandler


def _filter_qt_messages(mode, context, message):
    if "QFont::fromString" in message:
        return

    sys.stderr.write(message + "\n")


qInstallMessageHandler(_filter_qt_messages)


from PyQt5.QtWidgets import QApplication, QSystemTrayIcon

from lixie import Lixie
from triggers import Triggers
from actions import Launcher
from tray import build_tray


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Lixie")
    app.setQuitOnLastWindowClosed(False)

    triggers = Triggers()
    launcher = Launcher()

    lixie = Lixie()
    triggers.triggered.connect(lixie.on_event)

    lixie.setup_context_menu(
        app,
        triggers,
        launcher,
    )

    lixie.show()

    tray = None

    if QSystemTrayIcon.isSystemTrayAvailable():
        tray = build_tray(
            app,
            lixie,
            triggers,
            launcher,
        )
    else:
        print(
            "No system tray available - right click her or press Q to quit."
        )

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
