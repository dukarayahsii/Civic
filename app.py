import sys
from PyQt6.QtCore import Qt, QSize, QPoint
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QLineEdit,
    QPushButton, QFormLayout, QHBoxLayout, QVBoxLayout, QMessageBox
)


class TitleBar(QWidget):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.setFixedHeight(36)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 0, 6, 0)

        self.title = QLabel("E-Herts Giriş")
        layout.addWidget(self.title)
        layout.addStretch()

        self.min_btn = QPushButton("—")
        self.max_btn = QPushButton("")
        self.close_btn = QPushButton("X")

        for btn in (self.min_btn, self.max_btn, self.close_btn):
            btn.setFixedSize(32, 24)
            layout.addWidget(btn)

        self.min_btn.clicked.connect(self.parent.showMinimized)

        self.max_btn.setEnabled(False)
        self.max_btn.setVisible(False)

        self.close_btn.clicked.connect(self.parent.close)

        self._drag_pos = QPoint()

        self.setStyleSheet("""
            QWidget { background-color: #1f1f1f; }
            QLabel { font-weight: bold; }
            QPushButton {
                background: transparent;
                border: none;
                color: white;
                font-size: 12pt;
            }
            QPushButton:hover { background-color: #444; }
        """)

    def mouseDoubleClickEvent(self, event):
        event.ignore()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_pos = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.MouseButton.LeftButton:
            delta = event.globalPosition().toPoint() - self._drag_pos
            self.parent.move(self.parent.pos() + delta)
            self._drag_pos = event.globalPosition().toPoint()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowMinimizeButtonHint
        )

        self.resize(400, 240)
        self.setMinimumSize(QSize(350, 220))
        self.setMaximumSize(QSize(500, 300))

        root = QWidget()
        root_layout = QVBoxLayout(root)
        root_layout.setContentsMargins(0, 0, 0, 0)

        self.title_bar = TitleBar(self)
        root_layout.addWidget(self.title_bar)

        central = QWidget()
        main_layout = QVBoxLayout(central)

        title = QLabel("Welcome back, Please log into your account.")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 20px; font-weight: bold;")

        form = QFormLayout()
        form.setContentsMargins(30, 10, 30, 10)

        self.user_input = QLineEdit()
        self.pass_input = QLineEdit()
        self.num_input = QLineEdit()
        self.pass_input.setEchoMode(QLineEdit.EchoMode.Password)

        form.addRow("Your Username:", self.user_input)
        form.addRow("Your Phone Number:", self.num_input)
        form.addRow("Your Password:", self.pass_input)

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        self.login_button = QPushButton("Login")
        btn_layout.addWidget(self.login_button)

        main_layout.addWidget(title)
        main_layout.addLayout(form)
        main_layout.addLayout(btn_layout)

        root_layout.addWidget(central)
        self.setCentralWidget(root)

        self.login_button.clicked.connect(self.handle_login)

        self.setStyleSheet("""
            QMessageBox {
                background-color: #2b2b2b;
                color: #f0f0f0;
            }
            QMessageBox QLabel {
                color: #f0f0f0;
                font-size: 12pt;
            }
            QMessageBox QPushButton {
                background-color: #6ca0ff;
                border: none;
                border-radius: 4px;
                padding: 8px 16px;
                color: white;
                font-weight: 600;
                min-width: 80px;
            }
            QMessageBox QPushButton:hover {
                background-color: #5a8fff;
            }
            QMessageBox QPushButton:pressed {
                background-color: #4a7eef;
            }

            QWidget {
                background-color: #2b2b2b;
                color: #f0f0f0;
                font-family: Segoe UI;
                font-size: 11pt;
            }
            QLineEdit {
                background-color: #3c3f41;
                border: 1px solid #555;
                border-radius: 4px;
                padding: 4px 6px;
            }
            QPushButton {
                background-color: #6ca0ff;
                border-radius: 4px;
                padding: 6px 14px;
                font-weight: 600;
            }
        """)

    def showMaximized(self):
        return

    def handle_login(self):
        username = self.user_input.text().strip()
        numbr = self.num_input.text().strip()
        password = self.pass_input.text()

        if username == "admin" and password == "1234":
            msg = QMessageBox(self)
            msg.setWindowTitle("Login Successful")
            msg.setText(f"Welcome, {username}!")
            msg.setIcon(QMessageBox.Icon.Information)
            msg.setStandardButtons(QMessageBox.StandardButton.Ok)
            msg.exec()
        else:
            msg = QMessageBox(self)
            msg.setWindowTitle("Something went wrong...")
            msg.setText("Please check your credentials!")
            msg.setIcon(QMessageBox.Icon.Warning)
            msg.setStandardButtons(QMessageBox.StandardButton.Ok)
            msg.exec()
            self.pass_input.clear()
            self.pass_input.setFocus()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
