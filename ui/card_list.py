from PySide6.QtCore import Signal
from PySide6.QtWidgets import QLabel, QScrollArea, QVBoxLayout, QWidget

from ui.card_widget import ClipboardCard


class CardList(QScrollArea):
    refresh_requested = Signal()
    toast_requested = Signal(str)
    delete_requested = Signal(int)
    star_requested = Signal(int)
    note_requested = Signal(int)

    def __init__(self, image_dir="images"):
        super().__init__()
        self.image_dir = image_dir
        self.setObjectName("cardScrollArea")
        self.setWidgetResizable(True)

        self.container = QWidget()
        self.container.setObjectName("scrollWidget")
        self.layout = QVBoxLayout(self.container)
        self.layout.setContentsMargins(8, 8, 8, 8)
        self.layout.setSpacing(8)
        self.layout.addStretch()

        self.setWidget(self.container)

        self.empty_label = QLabel("📋")
        self.empty_label.setObjectName("emptyLabel")
        self.empty_label.setAlignment(
            self.empty_label.alignment() | self.empty_label.alignment()
        )
        self.empty_hint = QLabel("还没有复制记录\n试着复制一些文字吧")
        self.empty_hint.setObjectName("emptyHint")
        self.empty_hint.setAlignment(
            self.empty_hint.alignment() | self.empty_hint.alignment()
        )

    def set_entries(self, entries, storage):
        self._clear()
        if not entries:
            self.layout.addStretch(1)
            self.layout.addWidget(self.empty_label, 0)
            self.layout.addWidget(self.empty_hint, 0)
            self.layout.addStretch(2)
            return

        for entry in entries:
            card = ClipboardCard(entry, self.image_dir)
            card.copy_clicked.connect(self._make_copy_handler(storage))
            card.pin_clicked.connect(self._make_pin_handler(storage))
            card.star_clicked.connect(self._make_star_handler(storage))
            card.delete_clicked.connect(self._make_delete_handler(storage, entry))
            card.note_clicked.connect(self._make_note_handler(storage))
            self.layout.insertWidget(self.layout.count() - 1, card)

    def _clear(self):
        while self.layout.count() > 1:
            item = self.layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

    def _make_copy_handler(self, storage):
        def handler(entry_id):
            from PySide6.QtGui import QImage

            entries = storage.get_entries()
            for e in entries:
                if e["id"] == entry_id:
                    if e["type"] == "text":
                        from PySide6.QtWidgets import QApplication

                        QApplication.clipboard().setText(e["content"])
                    elif e["type"] == "image":
                        import os

                        path = os.path.join(storage.image_dir, e.get("image_path", ""))
                        if os.path.exists(path):
                            img = QImage(path)
                            QApplication.clipboard().setImage(img)
                    break
            self.toast_requested.emit("已复制到剪贴板")

        return handler

    def _make_pin_handler(self, storage):
        def handler(entry_id):
            storage.toggle_pin(entry_id)
            self.refresh_requested.emit()

        return handler

    def _make_star_handler(self, storage):
        def handler(entry_id):
            self.star_requested.emit(entry_id)

        return handler

    def _make_note_handler(self, storage):
        def handler(entry_id):
            self.note_requested.emit(entry_id)

        return handler

    def _make_delete_handler(self, storage, entry):
        def handler(entry_id):
            self.delete_requested.emit(entry_id)

        return handler
