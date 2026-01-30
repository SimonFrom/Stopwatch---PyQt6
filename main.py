from __future__ import annotations

from PySide6.QtWidgets import QApplication

from Widgets.clock import DigitalClock
import sys


def load_stylesheet(app, path):
    with open(path, "r", encoding="utf-8") as f:
        app.setStyleSheet(f.read())


if __name__ == "__main__":

    app = QApplication(sys.argv)
    load_stylesheet(app, "Styles/base.qss")
    w = DigitalClock()
    w.show()
    sys.exit(app.exec())