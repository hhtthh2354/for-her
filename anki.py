import sys
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit
app = QApplication([])

#главное окно
from interface.main_window import MainWindow
window = MainWindow()
window.show()

sys.exit(app.exec())

