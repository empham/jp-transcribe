"""Main application window and UI widgets for the JP Transcription Tool.

Builds the tkinter window and all controls. Delegates all audio operations
to Player — no pygame or audio logic lives here.

Typical usage::

    root = tk.Tk()
    app = App(root)
    root.mainloop()

Author:
    Emily (empham)

Version:
    0.1.0

License:
    MIT
"""

import tkinter as tk
from tkinter import filedialog
from app.player import Player


class App:
    """Builds and manages the main application window.

    Owns the Player instance and all tkinter widgets. Responds to user
    actions by calling Player methods and updating widget state to match.

    Attributes:
        root (tk.Tk): The top-level tkinter window.
        player (Player): The audio playback engine.
        file_label (tk.Label): Displays the name of the loaded file.
        play_btn (tk.Button): Toggles playback; disabled until a file loads.
    """

    def __init__(self, root: tk.Tk):
        """Initialise the App, create the Player, and build all widgets.

        Args:
            root (tk.Tk): The top-level tkinter window passed in from main.py.
        """
        self.root = root
        self.root.title("JP Transcription Tool")
        self.root.resizable(False, False)

        self.player = Player()

        self._build_ui()

    def _build_ui(self):
        """Create and lay out all widgets in the main window."""
        padding = {"padx": 16, "pady": 12}

        self.file_label = tk.Label(
            self.root,
            text="No file loaded",
            fg="gray",
            font=("Helvetica", 11),
            anchor="w",
            width=40,
        )
        self.file_label.grid(row=0, column=0, columnspan=2, **padding, sticky="w")

        open_btn = tk.Button(
            self.root,
            text="Open Audio File",
            command=self._open_file,
            width=18,
            font=("Helvetica", 11),
        )
        open_btn.grid(row=1, column=0, **padding)

        self.play_btn = tk.Button(
            self.root,
            text="▶  Play",
            command=self._toggle_playback,
            width=18,
            font=("Helvetica", 11),
            state="disabled",
        )
        self.play_btn.grid(row=1, column=1, **padding)

    def _open_file(self):
        """Open a file picker and load the selected audio file into the Player.

        Updates the file label with the chosen filename and enables the
        play button. Does nothing if the user cancels the dialog.
        """
        path = filedialog.askopenfilename(
            title="Select an audio file",
            filetypes=[("Audio files", "*.mp3 *.wav *.m4a *.ogg"), ("All files", "*.*")],
        )
        if not path:
            return

        self.player.load(path)

        filename = path.split("/")[-1]
        self.file_label.config(text=filename, fg="black")
        self.play_btn.config(state="normal")

    def _toggle_playback(self):
        """Toggle playback and update the play button label to match."""
        self.player.toggle()

        if self.player.is_playing:
            self.play_btn.config(text="⏸  Pause")
        else:
            self.play_btn.config(text="▶  Play")