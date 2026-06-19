"""Audio playback engine for the JP Transcription Tool.

Wraps pygame.mixer to provide simple play, pause, and toggle controls.
All audio logic lives here — the GUI never touches pygame directly.

Typical usage::

    player = Player()
    player.load("/audio/conversation.mp3")
    player.play()
    player.toggle()

Author:
    Emily (empham)

Version:
    0.1.0

License:
    MIT
"""

import pygame


class Player:
    """Manages audio file loading and playback state.

    Wraps pygame.mixer.music to provide a clean interface for the GUI.
    Only one file can be loaded at a time.

    Attributes:
        file_path (str | None): Path to the currently loaded audio file,
            or None if no file has been loaded yet.
        is_playing (bool): True if audio is currently playing.

    Note:
        pygame.mixer is initialised on instantiation. Only one Player
        instance should exist at a time.
    """

    def __init__(self):
        """Initialise the Player and start pygame's audio mixer."""
        pygame.mixer.init()
        self.file_path: str | None = None
        self.is_playing: bool = False

    def load(self, file_path: str):
        """Load an audio file from disk, ready for playback.

        Replaces any previously loaded file. Does not start playback.

        Args:
            file_path (str): Absolute or relative path to the audio file.
                Supports .mp3, .wav, .m4a, and .ogg via ffmpeg/pydub.

        Raises:
            pygame.error: If the file cannot be loaded by pygame.
        """
        self.file_path = file_path
        pygame.mixer.music.load(file_path)
        self.is_playing = False

    def play(self):
        """Start or resume playback.

        If audio is paused, resumes from the paused position.
        If audio has not started, plays from the beginning.
        Does nothing if no file is loaded or audio is already playing.
        """
        if self.file_path is None:
            return
        if not self.is_playing:
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.unpause()
            else:
                pygame.mixer.music.play()
            self.is_playing = True

    def pause(self):
        """Pause playback at the current position.

        Does nothing if audio is not currently playing.
        """
        if self.is_playing:
            pygame.mixer.music.pause()
            self.is_playing = False

    def toggle(self):
        """Play if paused, pause if playing.

        Convenience method for a single play/pause button in the GUI.
        """
        if self.is_playing:
            self.pause()
        else:
            self.play()