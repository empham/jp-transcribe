"""Custom QSlider subclass that draws the active loop region.

Promoted in Qt Designer to replace the plain QSlider on track_slider,
so pyside6-uic generates the correct import and instantiation.
"""

from PySide6.QtWidgets import QSlider
from PySide6.QtGui import QPainter, QColor, QPen
from PySide6.QtCore import Qt


class LoopSlider(QSlider):
    """QSlider that overlays a shaded band and edge lines for the loop region.

    The loop region is expressed in the same units as the slider's
    value (playback position in milliseconds), not pixels. set_loop_region()
    converts to pixel coordinates internally at paint time, so it stays
    correct even if the widget is resized.
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self._loop_start_ms = None
        self._loop_end_ms = None

    def set_loop_region(self, start_ms: int | None, end_ms: int | None):
        """Set or clear the loop region to render.

        Args:
            start_ms (int | None): Loop start position, or None to clear.
            end_ms (int | None): Loop end position, or None to clear.
        """
        self._loop_start_ms = start_ms
        self._loop_end_ms = end_ms
        self.update()  # trigger a repaint

    def paintEvent(self, event):
        """Draw the normal slider, then overlay the loop region if set."""
        super().paintEvent(event)

        if self._loop_start_ms is None or self._loop_end_ms is None:
            return

        maximum = self.maximum()
        if maximum <= 0:
            return

        # convert ms positions to x-coordinates across the widget width
        width = self.width()
        start_x = int((self._loop_start_ms / maximum) * width)
        end_x = int((self._loop_end_ms / maximum) * width)

        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # shaded band
        band_color = QColor(255, 200, 0, 90)  # translucent amber
        painter.fillRect(start_x, 0, end_x - start_x, self.height(), band_color)

        # edge lines
        line_color = QColor(255, 160, 0, 220)
        pen = QPen(line_color)
        pen.setWidth(2)
        painter.setPen(pen)
        painter.drawLine(start_x, 0, start_x, self.height())
        painter.drawLine(end_x, 0, end_x, self.height())

        painter.end()