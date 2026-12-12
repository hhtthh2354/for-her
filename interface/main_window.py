from PySide6.QtWidgets import QApplication, QWidget, QPushButton

#главное окно
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        screen = QApplication.primaryScreen().size()
        n = screen.width() - 400
        m = screen.height() - 400

        self.setWindowTitle("pon")
        self.resize(n, m)
        self.setStyleSheet("background-color: black;")

        button = QPushButton("добавить +", self)
        button.resize(500, 90)
        button.setStyleSheet("font-size: 24px;")
        button.move((n - button.width()) // 2, (m - button.height()) - 100)