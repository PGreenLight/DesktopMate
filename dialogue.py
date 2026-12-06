import random

from PyQt5.QtWidgets import QWidget
from PyQt5.QtGui import QPainter, QColor, QBrush, QPen, QPolygon, QFont, QFontMetrics
from PyQt5.QtCore import Qt, QTimer, QPoint, QRectF

import config
from config import BUBBLE_MS

COMPANION_LINES = {
    "cat": {
        "music": [
            "Oh yeah, this song is purrfect!",
            "Spotify?!",
            "you really wanna get distracted with music again?",
            "ready to ruin my nap",
        ],
        "late_night": [
            "Imma go take a nap",
            "You should go to bed silly hooman",
            "time to turn me off and enjoy your night",
            "its dark im scared, can we go to bed now?",
        ],
        "busy": [
            "its getting warmer keep me healthy",
            "Close some tabs silly",
            "did you open 500 chrome tabs again?",
            "i know you are busy but i need attention",
        ],
        "pet": [
            "ohom do that more offten",
            "mhm, yeh, keep doing that",
            "i could fool you into petting me all day",
            "you smell nice, i like you",
        ],
        "battery_low": [
            "feed me electricity silly",
            "low battery warning! plug me in",
            "find the charger before we black out!",
        ],
        "charging": [
            "electricity yum!",
            "i feel electiricity flow through me!",
            "it feels sad to be inside of a machine",
        ],
        "tossed": [
            "you silly don't throw me like that",
            "cats land on their feet but its still scary",
            "i belive i can fly!",
        ],
        "wake": [
            "stop annoying me im tried",
            "i was dreaming of a tuna can silly",
            "im awake alright? i was just thinking",
        ],
        "sleep": [
            "z.z.z",
            "nightmare of you leaving me",
            "dreaming of being real!",
        ],
        "idle_thought": [
            "You silly pet me sometimes",
            "don't leave me please!",
            "tell me something interesting silly",
            "your annoying how did ur family handle you",
        ],
    },
    "dog": {
        "music": [
            "i rather watch animations its more colorful",
            "don't turn it up too loud",
            "i like the visuals better",
            "i get sleepy with music",
        ],
        "late_night": [
            "i will take your space on the bed if you don't sleep",
            "i know i slept all day but we should sleep",
            "i can't keep my eyes open",
            "sometimes u gotta live like a dog and sleep all day",
        ],
        "busy": [
            "close some apps i need space to lay down",
            "are you hacking nasa again? cpu is screaming",
            "you are melting the cpu i don't know how to cool it down",
            "whatever you do, don't close me for more resources pls",
        ],
        "pet": [
            "yeah im a good boy, keep petting me",
            "i stand by your side till you pet me",
            "don't pet other dogs, just me",
            "hmm, i like it",
        ],
        "battery_low": [
            "low battery emergency!",
            "you don't care about me, do you? plug me in!",
            "i count to 10 u should plug me in before i finish 1 2 3...",
        ],
        "charging": [
            "good job you done it in time",
            "oh we survived this time",
            "be faster next time i was nearly dead",
        ],
        "tossed": [
            "Don't throw me u might break my legs!",
            "flying dog catch me ",
            "are u comparing me to a frisbee? i don't like it",
        ],
        "wake": [
            "don't wake me i'll bite you",
            "i was dreaming of a world where dogs rule the world",
            "i was seeing a nightmare of you leaving me alone",
        ],
        "sleep": [
            "Zzz...",
            "dreaming of chasing mail trucks... zzz",
            "wake me up when you have food",
        ],
        "idle_thought": [
            "Do you have food?",
            "Hey, why don't we eat something",
            "we can play throwing things and I'll run and bring them back",
            "we could eat something, right?",
        ],
    },
    "alien": {
        "music": [
            "processing terrestrial auditory vibrations...",
            "rhythmic atmospheric waves detected <*>",
            "this sound frequency pleases my antennae ~*~",
            "Earth audio tracks are strangely compelling",
        ],
        "late_night": [
            "warning: planetary nocturnal cycle exceeded [!]",
            "your planet rotation indicates sleep cycle (-.-)",
            "biological rest required for optimal cognition (u_u)zzZ",
            "Earthling, power down your visual receptors",
        ],
        "busy": [
            "core temperature rising rapidly... silicon distress detected",
            "immense thermal flux detected in primary processor! [!]",
            "are you attempting to calculate the meaning of the cosmos?",
            "thermal dissipation units engaged at maximum output",
        ],
        "pet": [
            "endorphin receptors stimulated! <3",
            "tactile interaction acknowledged. pleasant sensation.",
            "is this... alien affection? <3",
            "antennae glowing with happiness <*>",
        ],
        "battery_low": [
            "energy cell depletion imminent! locate power conduit! [!]",
            "warning: auxiliary power failing [!]",
            "planetary battery reserves below 20%",
        ],
        "charging": [
            "power influx detected. plasma cells charging [||||]",
            "energy grid interface active. *zap*",
            "recharging cosmic propulsion drive",
        ],
        "tossed": [
            "zero gravity propulsion engaged!! <*>",
            "anti-gravity thruster failure!!",
            "atmospheric trajectory destabilized! \\o/",
        ],
        "wake": [
            "hibernation cycle interrupted.",
            "sensors reactivated. greetings, Earthling.",
            "cosmic consciousness restored.",
        ],
        "sleep": [
            "entering stasis mode... (-.-)zzZ",
            "hibernating until further notice... (u_u)zzZ",
            "powering down sensory array zzz",
        ],
        "idle_thought": [
            "observing human keyboard keystrokes...",
            "transmitting research report back to mothership <*>",
            "fascinating desktop environment",
            "scanning local sector for cosmic anomalies",
        ],
    },
    # ai generated lines for robot companion for closest match for a robot
    "robot": {
        "music": [
            "audio stream registered. evaluating BPM...",
            "acoustic waveforms optimal. ~*~",
            "initiating audio enjoyment protocol",
            "synthesizing companion dance routine [o_o]",
        ],
        "late_night": [
            "system recommendation: power down for maintenance",
            "operating in extended hours mode. recharge advised.",
            "circuits indicate human fatigue threshold reached [!]",
            "sleep mode strongly recommended for user organism",
        ],
        "busy": [
            "ALERT: processor saturation at critical levels! [!]",
            "thermal dissipation fans at 100%! cooling requested!",
            "heavy computational payload processing...",
            "CPU silicon core approaching maximum operational capacity!",
        ],
        "pet": [
            "haptic sensor ping: affection detected! <3",
            "chassis warmth increased by 2.4 degrees! <3",
            "serotonin synthesis simulation initialized",
            "unit appreciates positive reinforcement [^_^]",
        ],
        "battery_low": [
            "CRITICAL: battery level low. connect AC adapter immediately. [!]",
            "voltage dropping! seeking energy supply! [!]",
            "power reserves depleted. shutdown warning!",
        ],
        "charging": [
            "external AC power connected. charging internal cells [||||]",
            "voltage nominal. charging initiated. *zap*",
            "current flowing smoothly into capacitor banks",
        ],
        "tossed": [
            "warning: unexpected g-forces detected! [!]",
            "trajectory calculation in progress! [O_O]",
            "accelerometer limits exceeded! flying!",
        ],
        "wake": [
            "rebooting from low-power state... online.",
            "standby mode disengaged. ready for instructions.",
            "systems operational. hello user.",
        ],
        "sleep": [
            "entering sleep/low-power standby mode... [-_ -]zzZ",
            "standby mode active. Zzz... (u_u)zzZ",
            "hibernating processor cores zzz",
        ],
        "idle_thought": [
            "system status: all diagnostics nominal. [OK]",
            "background calculations running smoothly.",
            "memory index optimized.",
            "scanning for pending tasks... idle.",
        ],
    },
}


def pick_line(event, companion=None):
    comp = str(companion or config.COMPANION).lower()
    pool = COMPANION_LINES.get(comp, COMPANION_LINES["cat"]).get(event)
    if not pool:
        pool = COMPANION_LINES["cat"].get(event)
    return random.choice(pool) if pool else None


class SpeechBubble(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(
            Qt.FramelessWindowHint
            | Qt.WindowStaysOnTopHint
            | Qt.Tool
            | Qt.X11BypassWindowManagerHint
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_ShowWithoutActivating)

        self.font = QFont("sans-serif", 10)
        self.setFont(self.font)

        self.text = ""
        self._hide_timer = QTimer(self)
        self._hide_timer.setSingleShot(True)
        self._hide_timer.timeout.connect(self.hide)

    def reposition(self, anchor):
        ax = anchor.x() + anchor.width() // 2 - self.width() // 2
        ay = anchor.y() - self.height() - 4
        self.move(ax, max(0, ay))

    def show_text(self, text, anchor):
        self.text = text
        fm = self.fontMetrics()
        raw_w = fm.horizontalAdvance(text)
        wrap_w = min(260, max(130, raw_w))
        rect = fm.boundingRect(0, 0, wrap_w, 2000, Qt.TextWordWrap, text)
        w = max(110, rect.width() + 32)
        h = max(42, rect.height() + 24)
        self.setFixedSize(w, h + 9)

        self.reposition(anchor)
        self.show()
        self.raise_()
        self.update()
        self._hide_timer.start(BUBBLE_MS)

    def paintEvent(self, event):
        if not self.text:
            return
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)

        w = self.width()
        h = self.height() - 9

        body_rect = QRectF(1.5, 1.5, w - 3, h - 3)

        bg_color = QColor(255, 255, 255, 245)
        border_color = QColor(120, 175, 235, 255)

        painter.setBrush(QBrush(bg_color))
        painter.setPen(QPen(border_color, 2))
        painter.drawRoundedRect(body_rect, 10, 10)

        cx = w / 2.0
        tail = QPolygon([
            QPoint(int(cx - 6), int(h - 1)),
            QPoint(int(cx + 6), int(h - 1)),
            QPoint(int(cx), int(h + 8)),
        ])
        painter.setPen(Qt.NoPen)
        painter.drawPolygon(tail)

        painter.setPen(QPen(border_color, 2))
        painter.drawLine(int(cx - 6), int(h - 1), int(cx), int(h + 8))
        painter.drawLine(int(cx + 6), int(h - 1), int(cx), int(h + 8))

        painter.setPen(QPen(QColor(40, 38, 55)))
        painter.setFont(self.font)
        text_rect = QRectF(14, 10, w - 28, h - 18)
        painter.drawText(text_rect, Qt.AlignCenter | Qt.TextWordWrap, self.text)
