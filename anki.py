import sys
from PySide6.QtWidgets import QApplication, QWidget, QPushButton

app = QApplication([])
screen = app.primaryScreen().size()

window = QWidget()
window.setWindowTitle("pon")
window.resize(screen.width(), screen.height())
window.setStyleSheet("background-color: black;")
button = QPushButton("добавить +", window)
button.resize(100, 20)
button.move((window.width() - button.width()) // 2, (window.height() - button.height()) // 2)

win1 = QWidget()
def click():
    win1.setWindowTitle("слово")
    win1.resize(400, 400)
    win1.show()

button.clicked.connect(click)
window.show()

sys.exit(app.exec())

