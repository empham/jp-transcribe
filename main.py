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
from PySide6.QtGui import QFontDatabase, QFont
from app.gui import MainWindow
import app.resources_rc


def main():
    """Create the QApplication and main window, then start the event loop."""
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()

    # Import custom font
    font_id = QFontDatabase.addApplicationFont(":/fonts/DotGothic16-Regular.ttf")
    families = QFontDatabase.applicationFontFamilies(font_id)
    if families:
         app.setFont(QFont(families[0], 10))  # Set the font size to 10
    else:
         print("Failed to load DotGothic16 font.")

    # Load the custom stylesheet
    with open("assets/style.qss", "r") as f:
            _style = f.read()
            app.setStyleSheet(_style)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()