
from PyQt5.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QSpinBox,
    QCheckBox,
    QPushButton,
    QLabel,
    QGroupBox,
    QComboBox,
)
from PyQt5.QtCore import Qt

import config
import autostart
from updater import UpdateWorker, restart_app


class SettingsDialog(QDialog):
    def __init__(self, lixie=None, triggers=None, parent=None):
        super().__init__(parent)

        self.lixie = lixie
        self.triggers = triggers
        self._worker = None

        self.setWindowTitle("Lixie Settings")
        self.setWindowFlags(
            self.windowFlags() & ~Qt.WindowContextHelpButtonHint
        )
        self.setMinimumWidth(340)

        main_layout = QVBoxLayout(self)

        appearance_group = QGroupBox("Appearance")
        app_layout = QFormLayout(appearance_group)

        self.companion_combo = QComboBox()

        companion_list = config.COMPANIONS + [
            c for c in config.custom_companions
                if c != ["placeholder"] and c != "placeholder"
        ]

        for companion in companion_list:
            self.companion_combo.addItem(
                companion.capitalize(),
                companion,
            )
        
        index = self.companion_combo.findData(
            config.COMPANION.lower()
        )

        if index >= 0:
            self.companion_combo.setCurrentIndex(index)

        app_layout.addRow(
            "Companion Look:",
            self.companion_combo,
        )

        self.scale_spin = QSpinBox()
        self.scale_spin.setRange(1, 10)
        self.scale_spin.setValue(config.SCALE)

        app_layout.addRow(
            "Sprite Scale:",
            self.scale_spin,
        )

        main_layout.addWidget(appearance_group)

        behavior_group = QGroupBox("Behavior & Senses")
        behavior_layout = QFormLayout(behavior_group)

        self.wander_check = QCheckBox("Autonomous Wandering")
        self.wander_check.setChecked(config.ALLOW_WANDER)

        behavior_layout.addRow(
            "Movement:",
            self.wander_check,
        )

        self.sleep_check = QCheckBox("Nap When Idle")
        self.sleep_check.setChecked(config.ALLOW_SLEEP)

        behavior_layout.addRow(
            "Sleep:",
            self.sleep_check,
        )

        self.cooldown_spin = QSpinBox()
        self.cooldown_spin.setRange(1, 120)
        self.cooldown_spin.setSuffix(" s")
        self.cooldown_spin.setValue(config.TALK_COOLDOWN_S)

        behavior_layout.addRow(
            "Speech Cooldown:",
            self.cooldown_spin,
        )

        self.cpu_spin = QSpinBox()
        self.cpu_spin.setRange(10, 100)
        self.cpu_spin.setSuffix(" %")
        self.cpu_spin.setValue(config.CPU_THRESHOLD)

        behavior_layout.addRow(
            "CPU Alert Threshold:",
            self.cpu_spin,
        )

        self.night_start_spin = QSpinBox()
        self.night_start_spin.setRange(0, 23)
        self.night_start_spin.setSuffix(":00")
        self.night_start_spin.setValue(config.NIGHT_START)

        behavior_layout.addRow(
            "Late Night Start:",
            self.night_start_spin,
        )

        self.night_end_spin = QSpinBox()
        self.night_end_spin.setRange(0, 23)
        self.night_end_spin.setSuffix(":00")
        self.night_end_spin.setValue(config.NIGHT_END)

        behavior_layout.addRow(
            "Late Night End:",
            self.night_end_spin,
        )

        self.poll_spin = QSpinBox()
        self.poll_spin.setRange(500, 30000)
        self.poll_spin.setSingleStep(500)
        self.poll_spin.setSuffix(" ms")
        self.poll_spin.setValue(config.POLL_MS)

        behavior_layout.addRow(
            "Sense Poll Rate:",
            self.poll_spin,
        )

        main_layout.addWidget(behavior_group)

        system_group = QGroupBox("System & Updates")
        system_layout = QVBoxLayout(system_group)

        self.autostart_check = QCheckBox("Start on login")
        self.autostart_check.setChecked(autostart.is_enabled())

        system_layout.addWidget(self.autostart_check)

        update_layout = QHBoxLayout()

        self.update_btn = QPushButton("Check for Updates")
        self.update_btn.clicked.connect(self._check_updates)

        update_layout.addWidget(self.update_btn)

        self.restart_btn = QPushButton("Restart Now")
        self.restart_btn.setVisible(False)
        self.restart_btn.clicked.connect(restart_app)

        update_layout.addWidget(self.restart_btn)

        system_layout.addLayout(update_layout)

        self.update_status = QLabel("")
        self.update_status.setWordWrap(True)

        system_layout.addWidget(self.update_status)

        main_layout.addWidget(system_group)

        button_layout = QHBoxLayout()
        button_layout.addStretch()

        self.save_btn = QPushButton("Save")
        self.save_btn.setDefault(True)
        self.save_btn.clicked.connect(self.save)

        button_layout.addWidget(self.save_btn)

        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.clicked.connect(self.reject)

        button_layout.addWidget(self.cancel_btn)

        main_layout.addLayout(button_layout)

    def _check_updates(self):
        self.update_btn.setEnabled(False)
        self.update_btn.setText("Checking...")

        self.update_status.setStyleSheet("color: #666;")
        self.update_status.setText(
            "Checking remote repository for updates..."
        )

        self.restart_btn.setVisible(False)

        self._worker = UpdateWorker(self)
        self._worker.finished.connect(self._on_update_finished)
        self._worker.start()

    def _on_update_finished(self, success, has_updated, msg):
        self.update_btn.setEnabled(True)
        self.update_btn.setText("Check for Updates")

        if success:
            color = "#28a745" if not has_updated else "#0066cc"

            self.update_status.setStyleSheet(
                f"color: {color}; font-weight: bold;"
            )

            if has_updated:
                self.restart_btn.setVisible(True)

        else:
            self.update_status.setStyleSheet("color: #dc3545;")
            self.update_status.setText(msg)

    def save(self):
        new_companion = self.companion_combo.currentData()
        new_scale = self.scale_spin.value()
        new_cooldown = self.cooldown_spin.value()
        new_cpu = self.cpu_spin.value()
        new_night_start = self.night_start_spin.value()
        new_night_end = self.night_end_spin.value()
        new_poll = self.poll_spin.value()

        new_wander = self.wander_check.isChecked()
        new_sleep = self.sleep_check.isChecked()

        config.COMPANION = new_companion
        config.SPRITESHEET = config.get_spritesheet(new_companion)
        config.SCALE = new_scale
        config.DISPLAY_SIZE = config.SPRITE_SIZE * new_scale

        config.TALK_COOLDOWN_S = new_cooldown
        config.CPU_THRESHOLD = new_cpu
        config.NIGHT_START = new_night_start
        config.NIGHT_END = new_night_end
        config.POLL_MS = new_poll

        config.ALLOW_WANDER = new_wander
        config.ALLOW_SLEEP = new_sleep

        config.save_user_settings({
            "COMPANION": new_companion,
            "SCALE": new_scale,
            "TALK_COOLDOWN_S": new_cooldown,
            "CPU_THRESHOLD": new_cpu,
            "NIGHT_START": new_night_start,
            "NIGHT_END": new_night_end,
            "POLL_MS": new_poll,
            "ALLOW_WANDER": new_wander,
            "ALLOW_SLEEP": new_sleep,
        })

        autostart.set_enabled(
            self.autostart_check.isChecked()
        )

        if self.lixie:
            self.lixie.set_companion(new_companion)
            self.lixie.apply_scale()

        if self.triggers:
            self.triggers.timer.setInterval(new_poll)

        self.accept()


_settings_instance = None


def open_settings(lixie=None, triggers=None, check_updates=False):
    global _settings_instance

    if (
        _settings_instance is None
        or not _settings_instance.isVisible()
    ):
        _settings_instance = SettingsDialog(
            lixie=lixie,
            triggers=triggers,
        )
        _settings_instance.show()

    else:
        _settings_instance.activateWindow()
        _settings_instance.raise_()

    if check_updates and _settings_instance:
        _settings_instance._check_updates()
