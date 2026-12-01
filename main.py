import sys
from PySide6.QtWidgets import QApplication
from UI.login_window import LoginWindow


# Titik masuk aplikasi: membuat aplikasi Qt lalu membuka jendela login
def main():
    app = QApplication(sys.argv)

    window = LoginWindow()
    window.showMaximized()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
