
# expermental should not put in main branch yet!

from PyQt5.QtCore import Qt, QRect
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtWidgets import QWidget, QAction
from PyQt5.QtWidgets.QWidget import height
from vtkmodules.util.colors import violet


class pupup_menu(QWidget):
    def __init__(self, parent=None):

        super().__init__(parent)

        self.setWindowFlags(Qt.Popup | Qt.FramelessWindowHint)
        self.setFixedWidth(190)
        self.item = [] # menu list components should be added update: added!
        # im too sleepy to comment T_T
        self.hovered = -1
        self.height_total = 4
        # colors i know its messed up i just can't think properly now!
        self.bg = QColor("tomato")
        self.border = QColor("white")
        self.text = QColor("black")
        self.hover = QColor("blue")
        self.accent = QColor("dark green")

    # adding actions to menu
    def addAction(self, name):
        actions = QAction(name, self)
        self.item.append(actions)
        self.height_total += 30
        self.setFixedWidth(self.height_total)
        return actions

    # adding separators to menu
    def add_separators(self):
        self.item.append(None)
        self.height_total += 9
        self.setFixedWidth(self.height_total)

    #drawing menu
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(event.rect(), self.bg)
        painter.setPen(QPen(self.border, 1))
        painter.drawRect(self.rect().adjusted(0, 0, -1, -1))

        y = 2

        for i, item in enumerate(self.item):
            if item is None:
                painter.setPen(QPen(QColor("violet"), 1))
                painter.drawLine(8, y + 4, self.width() - 8, y + 4)
                y += 9
                continue
            rect = QRect(2, y, self.width() - 4, 30)

            if i == self.hovered:
                painter.fillRect(rect, self.hover)

            if item.checkable:
                painter.setpen(self.accent if item.isChecked() else self.text)
                painter.drawText(10, y + 20, "\u2713" if item.isChecked() else " ")

            painter.setPen(self.text if item.isEnabled() else QColor("royalblue"))
            painter.drawText(29 if item.isChackable() else 10, y + 20, item.text())

            y += 30

    def mouseMoveEvent(self, event):
        y = 2
        index = -1

        for i, item in enumerate(self.item)
            height = 9 if item is None else 30

            if y <= event.y() < y + height and item is not None:
                index = i
                break
            y += height
        if index != self.hovered:
            self.hovered = index
            self.update()

    def mousePressEvent(self, event):
        if event.button() != Qt.LeftButton:
            return

        y = 2

        for item in self.item:
            height = 9 if item is None else 30

            if y <= event.y() < y + height:
                if item and item.isChecked():
                    item.trigger()

            y += height

    def exec_(self, p):
        self.move(p)
        self.show()
        self.raise_()



