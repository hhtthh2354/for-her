import sys
from PySide6.QtWidgets import QApplication, QWidget

app = QApplication([])

window = QWidget()
window.setWindowTitle("pon")
window.resize(800, 800)
window.setStyleSheet("background-color: red;")
window.show()

sys.exit(app.exec())

