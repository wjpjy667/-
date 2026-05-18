import os
from datetime import datetime

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout,
)


def relative_time(iso_str):
    try:
        dt = datetime.fromisoformat(iso_str)
    except ValueError:
        return iso_str
    now = datetime.now()
    diff = now - dt
    seconds = diff.total_seconds()

    if seconds < 60:
        return "刚刚"
    elif seconds < 3600:
        return f"{int(seconds // 60)}分钟前"
    elif seconds < 86400:
        return f"{int(seconds // 3600)}小时前"
    elif seconds < 172800:
        return f"昨天 {dt.strftime('%H:%M')}"
    else:
        return dt.strftime("%m-%d %H:%M")


class ClipboardCard(QFrame):
    copy_clicked = Signal(int)
    pin_clicked = Signal(int)
    delete_clicked = Signal(int)
    star_clicked = Signal(int)
    note_clicked = Signal(int)

    def __init__(self, entry, image_dir="images"):
        super().__init__()
        self.entry = entry
        self.image_dir = image_dir

        is_pinned = entry["is_pinned"]
        is_starred = entry.get("is_starred", 0)
        if is_pinned:
            self.setObjectName("pinnedCard")
        else:
            self.setObjectName("clipboardCard")

        self.setCursor(Qt.PointingHandCursor)
        base_height = 70
        if is_starred and entry.get("note"):
            base_height = 90
        self.setFixedHeight(base_height)
        self._build_ui()

    def _build_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 10, 12, 10)
        layout.setSpacing(10)

        if self.entry["type"] == "image":
            self._add_thumbnail(layout)

        self._add_text_area(layout)
        self._add_actions(layout)

    def _add_thumbnail(self, layout):
        thumb = QLabel()
        thumb.setFixedSize(50, 50)
        thumb.setAlignment(Qt.AlignCenter)
        thumb.setStyleSheet("background:#21262d; border-radius:6px;")

        path = os.path.join(self.image_dir, self.entry.get("image_path", ""))
        if os.path.exists(path):
            pix = QPixmap(path)
            if not pix.isNull():
                pix = pix.scaled(50, 50, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                thumb.setPixmap(pix)
            else:
                thumb.setText("🖼")
        else:
            thumb.setText("🖼")
        layout.addWidget(thumb)

    def _add_text_area(self, layout):
        text_layout = QVBoxLayout()
        text_layout.setSpacing(3)

        preview_text = self.entry.get("preview", "")
        if len(preview_text) > 80:
            preview_text = preview_text[:80] + "..."

        preview = QLabel(preview_text)
        preview.setObjectName("previewLabel")
        preview.setWordWrap(True)
        preview.setMaximumHeight(32)
        text_layout.addWidget(preview)

        is_starred = self.entry.get("is_starred", 0)
        note = self.entry.get("note") or ""
        if is_starred:
            note_text = f"⭐ {note}" if note else "⭐ 点击添加备注..."
            note_label = QLabel(note_text)
            note_label.setObjectName("timeLabel")
            note_label.setCursor(Qt.PointingHandCursor)
            note_label.mousePressEvent = lambda e: self.note_clicked.emit(self.entry["id"])
            text_layout.addWidget(note_label)

        time_label = QLabel(relative_time(self.entry.get("created_at", "")))
        time_label.setObjectName("timeLabel")
        text_layout.addWidget(time_label)

        layout.addLayout(text_layout, 1)

    def _add_actions(self, layout):
        buttons = [
            ("⭐", self._on_star),
            ("📋", self._on_copy),
            ("📌", self._on_pin),
            ("🗑", self._on_delete),
        ]
        tooltips = {
            "⭐": "星标/取消星标",
            "📋": "复制到剪贴板",
            "📌": "置顶/取消置顶",
            "🗑": "删除",
        }
        for icon, handler in buttons:
            btn = QPushButton(icon)
            btn.setObjectName("actionBtn")
            btn.setToolTip(tooltips[icon])
            btn.clicked.connect(handler)
            layout.addWidget(btn)

    def _on_copy(self):
        self.copy_clicked.emit(self.entry["id"])

    def _on_pin(self):
        self.pin_clicked.emit(self.entry["id"])

    def _on_star(self):
        self.star_clicked.emit(self.entry["id"])

    def _on_delete(self):
        self.delete_clicked.emit(self.entry["id"])

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            pos = event.position().toPoint()
            if pos.x() > self.width() - 140:
                super().mousePressEvent(event)
                return
            self._on_copy()
        super().mousePressEvent(event)
