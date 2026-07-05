"""Entry point for the JP Transcription Tool.

Initialises the QApplication, creates the main window, and starts
the Qt event loop.

Run from the project root with::

    python main.py

Author:
    Your Name

Version:
    0.3.0

License:
    MIT
"""

import sys
from PySide6.QtWidgets import QApplication
from app.gui import MainWindow


def main():
    """Create the QApplication and main window, then start the event loop."""
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()

    with open("assets/style.qss", "r") as f:
            _style = f.read()
            app.setStyleSheet(_style)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()