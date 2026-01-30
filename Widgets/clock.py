from PySide6.QtCore import QTime, QTimer, Slot, Qt, QPoint, QEvent
from PySide6.QtWidgets import QApplication, QLCDNumber, QPushButton, QHBoxLayout, QGridLayout, QLayout, QLabel, QWidget
from PySide6.QtGui import QMouseEvent


class DigitalClock(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self._elapsedMs = 0

        self.dragPos: QPoint | None = None



        # LCD
        self.lcd = QLCDNumber(self)
        self.lcd.setSegmentStyle(QLCDNumber.SegmentStyle.Flat)
        self.lcd.setDigitCount(8)

        # Timer
        self.timer = QTimer(self)
        self.timer.setInterval(100)
        self.timer.timeout.connect(self.tick)

        # Buttons
        self.startButton = QPushButton("Start", self)
        self.pauseButton = QPushButton("Pause", self)
        self.resetButton = QPushButton("Reset", self)
        self.closeButton = QPushButton("Close", self)

        self.startButton.clicked.connect(self.startTimer)
        self.pauseButton.clicked.connect(self.pauseTimer)
        self.resetButton.clicked.connect(self.resetTimer)
        self.closeButton.clicked.connect(self.closeWindow)

        # Windowless
        self.setWindowFlags(
            Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint
        )
        #self.setAttribute(Qt.WA_TranslucentBackground)

        # Layout
        root = QGridLayout(self)
        root.addWidget(self.lcd, 0, 0, 1, 2)

        buttonRow = QHBoxLayout()
        buttonRow.addWidget(self.startButton)
        buttonRow.addWidget(self.resetButton)
        buttonRow.addWidget(self.pauseButton)
        buttonRow.addWidget(self.closeButton)

        root.addLayout(buttonRow, 1, 0, 1, 2)
        self.lcd.installEventFilter(self)

        self.render()

        self.setWindowTitle("Timer")
        self.resize(500, 200)


    def mousePressEvent(self, event: QMouseEvent):
        if event.button() == Qt.LeftButton:
            self.dragPos = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event: QMouseEvent):
        if event.buttons() & Qt.LeftButton and self.dragPos is not None:
            self.move(event.globalPosition().toPoint() - self.dragPos)
            event.accept()

    def mouseReleaseEvent(self, event: QMouseEvent):
        self.dragPos = None

    def eventFilter(self, obj, event):
        if event.type() == QEvent.MouseButtonPress:
            self.mousePressEvent(event)
        elif event.type() == QEvent.MouseMove:
            self.mouseMoveEvent(event)
        elif event.type() == QEvent.MouseButtonRelease:
            self.mouseReleaseEvent(event)
        return super().eventFilter(obj, event)



    def formatTime(self) -> str:
        totalSeconds = self._elapsedMs // 1000
        h = totalSeconds // 3600
        m = (totalSeconds % 3600) // 60
        s = totalSeconds % 60

        text = f"{h:02d}:{m:02d}:{s:02d}"

        # Blinking animation
        if (s % 2) == 0:
            text = text.replace(":", " ")

        return text

    def render(self) -> None:
        self.lcd.display(self.formatTime())

    @Slot()
    def tick(self) -> None:
        self._elapsedMs += self.timer.interval()
        self.render()

    @Slot()
    def resetTimer(self) -> None:
        self.timer.stop()
        self._elapsedMs = 0
        self.render()

    @Slot()
    def startTimer(self) -> None:
        if not self.timer.isActive():
            self.timer.start()

    @Slot()
    def pauseTimer(self) -> None:
        self.timer.stop()

    @Slot()
    def closeWindow(self):
        QApplication.quit()
