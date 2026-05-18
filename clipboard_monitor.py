import hashlib
import os
from datetime import datetime

from PySide6.QtCore import QObject, QTimer, Signal
from PySide6.QtGui import QImage


class ClipboardMonitor(QObject):
    new_content = Signal(str, object)

    def __init__(self, app, image_dir="images", interval=500):
        super().__init__()
        self.clipboard = app.clipboard()
        self.image_dir = image_dir
        self.last_hash = None
        os.makedirs(image_dir, exist_ok=True)

        self.timer = QTimer()
        self.timer.setInterval(interval)
        self.timer.timeout.connect(self._check_clipboard)

    def start(self):
        self.timer.start()
        self._check_clipboard()

    def stop(self):
        self.timer.stop()

    def _check_clipboard(self):
        image = self.clipboard.image()
        if not image.isNull():
            self._handle_image(image)
            return

        text = self.clipboard.text()
        if text and text.strip():
            self._handle_text(text)

    def _handle_text(self, text):
        h = hashlib.md5(text.encode("utf-8")).hexdigest()
        if h == self.last_hash:
            return
        self.last_hash = h
        preview = text[:100].replace("\n", " ")
        self.new_content.emit("text", {"content": text, "preview": preview})

    def _handle_image(self, image):
        data = image.bits()
        if data is None:
            return
        h = hashlib.md5(bytes(data)).hexdigest()
        if h == self.last_hash:
            return
        self.last_hash = h

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        filename = f"{timestamp}.png"
        filepath = os.path.join(self.image_dir, filename)
        image.save(filepath, "PNG")

        self.new_content.emit("image", {"image_path": filename, "preview": "[图片]"})
