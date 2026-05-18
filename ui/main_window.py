from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QInputDialog,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QStatusBar,
    QVBoxLayout,
    QWidget,
)

from ui.card_list import CardList
from ui.styles import STYLE_SHEET


class MainWindow(QMainWindow):
    def __init__(self, storage):
        super().__init__()
        self.storage = storage
        self.current_days = 3

        self.setWindowTitle("历史粘贴板")
        self.setMinimumSize(380, 500)
        self.resize(420, 640)
        self.setStyleSheet(STYLE_SHEET)

        self._build_top_bar()
        self._build_card_list()
        self._build_status_bar()

        central = QWidget()
        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self.top_bar)
        layout.addWidget(self.card_list, 1)
        self.setCentralWidget(central)

        self.refresh()

    def _build_top_bar(self):
        self.top_bar = QWidget()
        self.top_bar.setObjectName("topBar")
        self.top_bar.setFixedHeight(52)

        layout = QHBoxLayout(self.top_bar)
        layout.setContentsMargins(10, 8, 10, 8)
        layout.setSpacing(8)

        self.search_box = QLineEdit()
        self.search_box.setObjectName("searchBox")
        self.search_box.setPlaceholderText("搜索历史记录...")
        self.search_box.textChanged.connect(self.refresh)
        layout.addWidget(self.search_box, 1)

        self.day_selector = QComboBox()
        self.day_selector.setObjectName("daySelector")
        self.day_selector.addItems(["1天", "3天", "5天"])
        self.day_selector.setCurrentIndex(1)
        self.day_selector.currentIndexChanged.connect(self._on_days_changed)
        layout.addWidget(self.day_selector)

    def _build_card_list(self):
        self.card_list = CardList(self.storage.image_dir)
        self.card_list.refresh_requested.connect(self.refresh)
        self.card_list.toast_requested.connect(self.show_toast)
        self.card_list.delete_requested.connect(self._on_delete_requested)
        self.card_list.star_requested.connect(self._on_star_requested)
        self.card_list.note_requested.connect(self._on_note_requested)

    def _build_status_bar(self):
        self.status_bar = QStatusBar()
        self.status_bar.setFixedHeight(26)
        self.setStatusBar(self.status_bar)
        self._update_status()

    def _update_status(self):
        entries = self.storage.get_entries(days=self.current_days)
        pinned = sum(1 for e in entries if e["is_pinned"])
        self.status_bar.showMessage(
            f"共 {len(entries)} 条记录 | 保留 {self.current_days} 天内 | 置顶 {pinned} 条"
        )

    def refresh(self):
        search = self.search_box.text().strip()
        entries = self.storage.get_entries(search=search, days=self.current_days)
        self.card_list.set_entries(entries, self.storage)
        self._update_status()

    def _on_days_changed(self, index):
        days_map = {0: 1, 1: 3, 2: 5}
        self.current_days = days_map[index]
        self.storage.cleanup_old(self.current_days)
        self.refresh()

    def show_toast(self, text):
        toast = QLabel(text, self)
        toast.setObjectName("toastLabel")
        toast.setAlignment(Qt.AlignCenter)
        toast.adjustSize()
        x = (self.width() - toast.width()) // 2
        y = self.height() - 60
        toast.move(x, y)
        toast.show()
        QTimer.singleShot(1500, toast.deleteLater)

    def _on_delete_requested(self, entry_id):
        reply = QMessageBox.question(
            self,
            "确认删除",
            "确定要删除这条记录吗？",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            self.storage.delete_entry(entry_id)
            self.refresh()
            self.show_toast("已删除")

    def _on_star_requested(self, entry_id):
        self.storage.toggle_star(entry_id)
        self.refresh()

    def _on_note_requested(self, entry_id):
        entries = self.storage.get_entries(days=365)
        current_note = ""
        for e in entries:
            if e["id"] == entry_id:
                current_note = e.get("note") or ""
                break
        note, ok = QInputDialog.getText(
            self, "编辑备注", "为这条星标记录添加备注:",
            text=current_note,
        )
        if ok:
            self.storage.set_note(entry_id, note.strip())
            self.refresh()
            self.show_toast("备注已保存" if note.strip() else "备注已清除")

    def closeEvent(self, event):
        event.ignore()
        self.hide()
