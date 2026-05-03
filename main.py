import sys
from PySide6.QtWidgets import QApplication

from database.db_manager import DatabaseManager
from ui.main_window import MainWindow


def main():
    app = QApplication(sys.argv)

    db = DatabaseManager('movie.db')

    window = MainWindow(db)
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()