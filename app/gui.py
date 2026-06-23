"""Main application window and UI widgets for the JP Transcription Tool.

Builds the PySide6 window and all controls. Delegates all audio operations
to Player — no QMediaPlayer logic lives here.

Typical usage::

    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()

Author:
    Emily (empham)

Version:
    0.2.0

License:
    MIT
"""

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QLabel,
    QPushButton, QHBoxLayout, QVBoxLayout, QFileDialog
)
from PySide6.QtCore import (Qt, QSize)
from app.player import Player


class MainWindow(QMainWindow):
    """Builds and manages the main application window.

    Owns the Player instance and all UI widgets. Responds to user
    actions via Qt signals connected to handler methods.

    Attributes:
        player (Player): The audio playback engine.
        file_label (QLabel): Displays the name of the loaded file.
        play_btn (QPushButton): Toggles playback; disabled until a file loads.
    """

    def __init__(self):
        """Initialise the MainWindow, create the Player, and build all widgets."""
        super().__init__()  # calls parent initializer
        self.setWindowTitle("JP Transcription Tool")
        self.setFixedSize(QSize(512, 512)) #(w,h)

        self.player = Player()

        self._build_ui()

    def _build_ui(self):
        """Create and lay out all widgets in the main window.

        Uses a central widget with a QVBoxLayout containing a file
        label row and a button row via QHBoxLayout.
        """
        # --- Central widget and root layout ---
        central = QWidget()
        self.setCentralWidget(central)
        root_layout = QVBoxLayout(central)
        root_layout.setContentsMargins(16, 16, 16, 16)
        root_layout.setSpacing(12)

        # --- File label ---
        self.file_label = QLabel("No file loaded")
        self.file_label.setAlignment(Qt.AlignLeft)
        self.file_label.setStyleSheet("color: gray; font-size: 13px;")
        root_layout.addWidget(self.file_label)

        # --- Button row ---
        btn_row = QHBoxLayout()
        btn_row.setSpacing(12)

        open_btn = QPushButton("Open Audio File")
        open_btn.setFixedHeight(36)
        # signal: clicked fires _open_file when button is pressed
        open_btn.clicked.connect(self._open_file)
        btn_row.addWidget(open_btn)

        self.play_btn = QPushButton("▶  Play")
        self.play_btn.setFixedHeight(36)
        self.play_btn.setEnabled(False)  # disabled until a file is loaded
        # signal: clicked fires _toggle_playback when button is pressed
        self.play_btn.clicked.connect(self._toggle_playback)
        btn_row.addWidget(self.play_btn)

        root_layout.addLayout(btn_row)

    def _open_file(self):
        """Open a file picker and load the selected audio file into the Player.

        Updates the file label with the chosen filename and enables the
        play button. Does nothing if the user cancels the dialog.
        """
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Select an audio file",
            "",
            "Audio Files (*.mp3 *.wav *.m4a *.ogg);;All Files (*)"
        )
        if not path:
            return

        self.player.load(path)

        filename = path.split("/")[-1]
        self.file_label.setText(filename)
        self.file_label.setStyleSheet("color: white; font-size: 13px;")
        self.play_btn.setEnabled(True)

    def _toggle_playback(self):
        """Toggle playback and update the play button label to match."""
        self.player.toggle()

        if self.player.is_playing:
            self.play_btn.setText("⏸  Pause")
        else:
            self.play_btn.setText("▶  Play")