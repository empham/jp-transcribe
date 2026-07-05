"""Audio playback engine for the JP Transcription Tool.

Wraps PySide6's QMediaPlayer to provide play, pause, toggle, seek,
and loop controls. All audio logic lives here — the GUI never touches
QMediaPlayer directly.

Typical usage::

    player = Player()
    player.load("/audio/conversation.mp3")
    player.play()
    player.seek_forward()

Author:
    Your Name

Version:
    0.3.0

License:
    MIT
"""

from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtCore import QUrl


class Player:
    """Manages audio file loading, playback state, and seeking.

    Wraps QMediaPlayer and QAudioOutput to provide a clean interface
    for the GUI. Only one file can be loaded at a time.

    Attributes:
        file_path (str | None): Path to the currently loaded audio file,
            or None if no file has been loaded yet.
        is_playing (bool): True if audio is currently playing.
        media_player (QMediaPlayer): Exposed so the GUI can connect to
            its signals (positionChanged, durationChanged).

    Note:
        A QApplication must exist before instantiating this class,
        as QMediaPlayer depends on the Qt event loop.
    """

    SEEK_STEP_MS = 5000  # 5 seconds in milliseconds

    def __init__(self):
        """Initialise the Player, QMediaPlayer, and audio output."""
        self.media_player = QMediaPlayer()
        self._audio_output = QAudioOutput()
        self.media_player.setAudioOutput(self._audio_output)
        self._audio_output.setVolume(1.0)

        self.file_path: str | None = None
        self.is_playing: bool = False

    def load(self, file_path: str):
        """Load an audio file from disk, ready for playback.

        Replaces any previously loaded file. Does not start playback.

        Args:
            file_path (str): Absolute path to the audio file.
                Supports .mp3, .wav, .m4a, and .ogg.
        """
        self.file_path = file_path
        self.media_player.setSource(QUrl.fromLocalFile(file_path))
        self.is_playing = False

    def play(self):
        """Start or resume playback from the current position.

        Does nothing if no file is loaded or audio is already playing.
        """
        if self.file_path is None:
            return
        if not self.is_playing:
            self.media_player.play()
            self.is_playing = True

    def pause(self):
        """Pause playback at the current position.

        Does nothing if audio is not currently playing.
        """
        if self.is_playing:
            self.media_player.pause()
            self.is_playing = False

    def toggle(self):
        """Play if paused, pause if playing.

        Convenience method for the play/pause button in the GUI.
        """
        if self.is_playing:
            self.pause()
        else:
            self.play()

    def seek_forward(self):
        """Seek forward by SEEK_STEP_MS milliseconds.

        Clamps to the end of the track if the seek would overshoot.
        """
        duration = self.media_player.duration()
        new_pos = min(self.media_player.position() + self.SEEK_STEP_MS, duration)
        self.media_player.setPosition(new_pos)

    def seek_backward(self):
        """Seek backward by SEEK_STEP_MS milliseconds.

        Clamps to zero if the seek would undershoot.
        """
        new_pos = max(self.media_player.position() - self.SEEK_STEP_MS, 0)
        self.media_player.setPosition(new_pos)

    def seek_to(self, position_ms: int):
        """Seek to an absolute position in the track.

        Called when the user drags the track slider.

        Args:
            position_ms (int): Target position in milliseconds.
        """
        self.media_player.setPosition(position_ms)