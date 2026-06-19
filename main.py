"""Entry point for the JP Transcription Tool.

Initialises the tkinter root window, hands it to the App class,
and starts the main event loop.

Run from the project root with::

    python main.py

Author:
    Emily (empham)

Version:
    0.1.0

License:
    MIT
"""

import tkinter as tk
from app.gui import App


def main():
    """Create the root window and start the application."""
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()