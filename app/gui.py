"""Main application window for the JP Transcription Tool.

Loads the compiled Qt Designer UI, wires all signals to handlers,
and delegates audio operations to Player.

Typical usage::

    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()

Author:
    Your Name

Version:
    0.3.0

License:
    MIT
"""

from PySide6.QtWidgets import QMainWindow, QFileDialog
from PySide6.QtGui import QPixmap, QIcon, QMovie
from PySide6.QtCore import Qt, QSize
from app.player import Player, LoopMode
from app.ui_main_window import Ui_MainWindow
import app.resources_rc


class MainWindow(QMainWindow):
    """Builds and manages the main application window.

    Loads the Designer-generated UI, owns the Player instance, and
    connects all widget signals to their handler methods.

    Attributes:
        ui (Ui_MainWindow): The compiled Designer UI — all widgets
            are accessed through this object (e.g. self.ui.play_pause_btn).
        player (Player): The audio playback engine.
        _slider_held (bool): True while the user is dragging the slider,
            used to prevent the slider jumping back during drag.

    Note:
        Never edit ui_main_window.py directly — regenerate it with
        pyside6-uic whenever the Designer layout changes.
    """

    def __init__(self):
        """Initialise the MainWindow, load the UI, and wire all signals."""
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.player = Player()
        self._slider_held = False

        self._connect_signals()
        self._init_display()
        self._init_icons()

    # ------------------------------------------------------------------
    # Setup
    # ------------------------------------------------------------------

    def _connect_signals(self):
        """Connect all widget signals to their handler methods.

        Groups connections by widget for readability. Add new connections
        here as new controls are introduced.
        """
        # buttons
        self.ui.load_btn.clicked.connect(self._open_file)
        self.ui.play_pause_btn.pressed.connect(self._on_play_pause_pressed)
        self.ui.play_pause_btn.clicked.connect(self._toggle_playback)
        self.ui.forward_btn.clicked.connect(self._on_forward_clicked)
        self.ui.back_btn.clicked.connect(self._on_back_clicked)
        self.ui.loop_btn.clicked.connect(self._on_loop_clicked)

        # press-state icon feedback for buttons with a fixed idle icon
        self._wire_press_effect(
            self.ui.forward_btn,
            ":/icons/forward-btn.png",
            ":/icons/forward-btn-pressed.png",
        )
        self._wire_press_effect(
            self.ui.back_btn,
            ":/icons/back-btn.png",
            ":/icons/back-btn-pressed.png",
        )

        # track slider — user interaction
        self.ui.track_slider.sliderPressed.connect(self._on_slider_pressed)
        self.ui.track_slider.sliderReleased.connect(self._on_slider_released)

        # media player signals — keep slider and UI in sync with playback
        self.player.media_player.positionChanged.connect(self._on_position_changed)
        self.player.media_player.durationChanged.connect(self._on_duration_changed)

    def _wire_press_effect(self, button, idle_icon: str, pressed_icon: str):
        """Wire press/release signals to swap a button's icon for feedback.

        Use this for buttons whose idle icon is fixed (i.e. doesn't depend
        on any playback state). For stateful buttons like play_pause_btn,
        wire the pressed handler manually instead — see
        _on_play_pause_pressed for why.

        Args:
            button (QPushButton): The button to wire press feedback for.
            idle_icon (str): Resource path (":/icons/...") shown at rest
                and restored on release.
            pressed_icon (str): Resource path shown while the button is
                held down.
        """
        button.pressed.connect(lambda: button.setIcon(QIcon(pressed_icon)))
        button.released.connect(lambda: button.setIcon(QIcon(idle_icon)))
        
    def _init_icons(self):
        """Set icons and scale them to match button dimensions."""
        icon_size = QSize(80, 80)  # match whatever fixed size you set in Designer

        self.ui.play_pause_btn.setIcon(QIcon(":/icons/play-btn-red.png"))
        self.ui.play_pause_btn.setIconSize(icon_size)

        self.ui.forward_btn.setIcon(QIcon(":/icons/forward-btn.png"))
        self.ui.forward_btn.setIconSize(icon_size)

        self.ui.back_btn.setIcon(QIcon(":/icons/back-btn.png"))
        self.ui.back_btn.setIconSize(icon_size)

        self.ui.load_btn.setIcon(QIcon(":/icons/load-btn-default.png"))
        self.ui.load_btn.setIconSize(icon_size)

        self.ui.track_back_btn.setIcon(QIcon(":/icons/track-back-btn.png"))
        self.ui.track_back_btn.setIconSize(icon_size)

        self.ui.track_forward_btn.setIcon(QIcon(":/icons/track-forward-btn.png"))
        self.ui.track_forward_btn.setIconSize(icon_size)

        self.ui.loop_btn.setIcon(QIcon(":/icons/loop-btn-default.png"))
        self.ui.loop_btn.setIconSize(icon_size)

    def _init_display(self):
        """Set initial widget states before any file is loaded.

        Disables playback controls and sets placeholder graphics.
        """
        # disable all playback controls until a file is loaded
        self._set_playback_controls_enabled(False)

        # # center display GIF
        # self._movie = QMovie(":/backgrounds/deku-bakugo.gif")
        # self.ui.center_display.setMovie(self._movie)
        # self.ui.center_display.setScaledContents(True)
        # self._movie.start()

        # status indicator
        self.ui.on_air_sign.setPixmap(QPixmap(":/icons/on-air-default.png"))
        self.ui.on_air_sign.setScaledContents(True)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _set_playback_controls_enabled(self, enabled: bool):
        """Enable or disable all playback controls as a group.

        Args:
            enabled (bool): True to enable controls, False to disable.
        """
        self.ui.play_pause_btn.setEnabled(enabled)
        self.ui.forward_btn.setEnabled(enabled)
        self.ui.back_btn.setEnabled(enabled)
        self.ui.track_slider.setEnabled(enabled)
        self.ui.loop_btn.setEnabled(enabled)

    def _update_loop_markers(self):
        """Sync the track slider's loop-region overlay to the player's state."""
        if self.player.loop_mode == LoopMode.OFF:
            self.ui.track_slider.set_loop_region(None, None)
        else:
            self.ui.track_slider.set_loop_region(
                self.player._loop_start_ms, self.player._loop_end_ms
            )
    # ------------------------------------------------------------------
    # Handlers
    # ------------------------------------------------------------------

    def _open_file(self):
        """Open a file picker and load the selected audio file into Player.

        Enables playback controls and updates the status indicator on
        success. Does nothing if the user cancels the dialog.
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
        self._set_playback_controls_enabled(True)
        self._update_loop_icon(self.player.loop_mode)
        self._update_loop_markers()

        # update load button icon to indicate a file is loaded
        self.ui.load_btn.setIcon(QIcon(":/icons/load-btn-active.png"))

        # swap status indicator to file-loaded state
        self.ui.on_air_sign.setPixmap(QPixmap(":/icons/on-air-active.png"))

    def _toggle_playback(self):
        """Toggle playback and update the play/pause button icon."""
        self.player.toggle()

        # swap icon based on state — uncomment when assets are ready
        if self.player.is_playing:
            self.ui.play_pause_btn.setIcon(QIcon(":/icons/pause-btn-red.png"))
        else:
            self.ui.play_pause_btn.setIcon(QIcon(":/icons/play-btn-red.png"))

    def _on_loop_clicked(self):
        """Cycle the loop state and update the button icon."""
        mode = self.player.cycle_loop()
        self._update_loop_icon(mode)
        self._update_loop_markers()

    def _on_forward_clicked(self):
        """Seek forward. player.seek_forward() cancels any active loop
        internally, so the icon here just reflects the resulting state.
        """
        self.player.seek_forward()
        self._update_loop_icon(self.player.loop_mode)
        self._update_loop_markers()

    def _on_back_clicked(self):
        """Seek backward. player.seek_backward() cancels any active loop
        internally, so the icon here just reflects the resulting state.
        """
        self.player.seek_backward()
        self._update_loop_icon(self.player.loop_mode)
        self._update_loop_markers()

    def _update_loop_icon(self, mode: LoopMode):
        """Set the loop button icon to match the given loop state.

        Args:
            mode (LoopMode): the loop state to reflect.
        """
        icon_map = {
            LoopMode.OFF: ":/icons/loop-btn-default.png",
            LoopMode.FIVE: ":/icons/loop-btn-5.png",
            LoopMode.TEN: ":/icons/loop-btn-10.png",
        }
        self.ui.loop_btn.setIcon(QIcon(icon_map[mode]))

    def _on_play_pause_pressed(self):
        """Show the pressed-state icon immediately on mouse-down."""
        if self.player.is_playing:
            self.ui.play_pause_btn.setIcon(QIcon(":/icons/pause-btn-red-pressed.png"))
        else:
            self.ui.play_pause_btn.setIcon(QIcon(":/icons/play-btn-red-pressed.png"))

    def _on_slider_pressed(self):
        """Record that the user has grabbed the slider.

        Prevents positionChanged from fighting the user's drag.
        """
        self._slider_held = True

    def _on_slider_released(self):
        """Seek to the slider position when the user releases it."""
        self._slider_held = False
        position_ms = self.ui.track_slider.value()
        self.player.seek_to(position_ms)
        self._update_loop_icon(self.player.loop_mode)
        self._update_loop_markers()

    def _on_position_changed(self, position_ms: int):
        """Update the track slider as audio plays.

        Args:
            position_ms (int): Current playback position in milliseconds,
                emitted automatically by QMediaPlayer.
        """
        if not self._slider_held:
            self.ui.track_slider.setValue(position_ms)

    def _on_duration_changed(self, duration_ms: int):
        """Set the slider maximum when a file is loaded.

        Args:
            duration_ms (int): Total duration of the loaded file in
                milliseconds, emitted automatically by QMediaPlayer.
        """
        self.ui.track_slider.setMaximum(duration_ms)