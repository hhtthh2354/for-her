import sys
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit

app = QApplication([])
screen = app.primaryScreen().size()

n = screen.width() - 400
m = screen.height() - 400
window = QWidget()
window.setWindowTitle("pon")
window.resize(n, m)
window.setStyleSheet("background-color: black;")
button = QPushButton("добавить +", window)
button.resize(500, 90)
button.setStyleSheet("font-size: 24px;")
button.move((n - button.width()) // 2, (m - button.height()) - 100)

win1 = QWidget()
text = QLineEdit(win1)
def click():
    win1.setWindowTitle("слово")
    win1.resize(400, 400)
    win1.show()

button.clicked.connect(click)
window.show()

sys.exit(app.exec())

