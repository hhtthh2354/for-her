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

window.show()

sys.exit(app.exec())

