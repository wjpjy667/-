STYLE_SHEET = """
/* ============================================
   历史粘贴板 — 高级暗色主题
   ============================================ */

/* 主窗口 */
QMainWindow {
    background-color: #0d1117;
}

/* 顶部栏 */
QWidget#topBar {
    background-color: #161b22;
    border-bottom: 1px solid #21262d;
}

/* 搜索框 */
QLineEdit#searchBox {
    padding: 8px 14px;
    border: 1px solid #30363d;
    border-radius: 8px;
    background-color: #0d1117;
    font-size: 13px;
    font-family: "Microsoft YaHei";
    color: #e6edf3;
    selection-background-color: #388bfd26;
}
QLineEdit#searchBox:focus {
    border-color: #58a6ff;
}
QLineEdit#searchBox::placeholder {
    color: #484f58;
}

/* 天数下拉 */
QComboBox#daySelector {
    padding: 6px 10px;
    border: 1px solid #30363d;
    border-radius: 8px;
    background-color: #0d1117;
    font-size: 12px;
    font-family: "Microsoft YaHei";
    color: #e6edf3;
    min-width: 70px;
}
QComboBox#daySelector:hover {
    border-color: #58a6ff;
}
QComboBox#daySelector::drop-down {
    border: none;
    width: 20px;
}
QComboBox#daySelector QAbstractItemView {
    background-color: #161b22;
    border: 1px solid #30363d;
    border-radius: 6px;
    color: #e6edf3;
    selection-background-color: #1f2a37;
    outline: none;
}

/* 卡片 — 普通 */
QFrame#clipboardCard {
    background-color: #161b22;
    border: 1px solid #21262d;
    border-radius: 8px;
}
QFrame#clipboardCard:hover {
    border-color: #30363d;
    background-color: #1a1f28;
}

/* 卡片 — 置顶 */
QFrame#pinnedCard {
    background-color: #161b22;
    border: 1px solid #21262d;
    border-left: 3px solid #58a6ff;
    border-radius: 8px;
}

/* 预览文字 */
QLabel#previewLabel {
    font-size: 13px;
    font-family: "Microsoft YaHei";
    color: #e6edf3;
    padding: 0px;
}

/* 时间戳 */
QLabel#timeLabel {
    font-size: 11px;
    font-family: "Microsoft YaHei";
    color: #8b949e;
}

/* 操作按钮 */
QPushButton#actionBtn {
    background: transparent;
    border: none;
    font-size: 14px;
    padding: 4px 6px;
    border-radius: 6px;
    min-width: 30px;
    min-height: 30px;
    color: #8b949e;
}
QPushButton#actionBtn:hover {
    background-color: #30363d;
    color: #e6edf3;
}

/* 滚动区域 */
QScrollArea#cardScrollArea {
    border: none;
    background-color: transparent;
}
QScrollArea#cardScrollArea QWidget#scrollWidget {
    background-color: transparent;
}

/* 滚动条 */
QScrollBar:vertical {
    background: transparent;
    width: 6px;
    margin: 0;
}
QScrollBar::handle:vertical {
    background: #30363d;
    border-radius: 3px;
    min-height: 30px;
}
QScrollBar::handle:vertical:hover {
    background: #484f58;
}
QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0;
}
QScrollBar::add-page:vertical,
QScrollBar::sub-page:vertical {
    background: transparent;
}

/* 空状态 */
QLabel#emptyLabel {
    font-size: 36px;
    font-family: "Microsoft YaHei";
    color: #21262d;
    padding: 40px;
}
QLabel#emptyHint {
    font-size: 13px;
    font-family: "Microsoft YaHei";
    color: #484f58;
}

/* 状态栏 */
QStatusBar {
    background-color: #161b22;
    border-top: 1px solid #21262d;
    font-size: 11px;
    font-family: "Microsoft YaHei";
    color: #8b949e;
    padding: 2px 8px;
}

/* Toast 提示 */
QLabel#toastLabel {
    background-color: #30363d;
    color: #e6edf3;
    font-size: 12px;
    font-family: "Microsoft YaHei";
    padding: 8px 20px;
    border-radius: 8px;
    border: 1px solid #484f58;
}

/* 对话框 */
QMessageBox {
    background-color: #161b22;
    color: #e6edf3;
}
QMessageBox QLabel {
    color: #e6edf3;
    font-family: "Microsoft YaHei";
    font-size: 13px;
}
QMessageBox QPushButton {
    background-color: #21262d;
    color: #e6edf3;
    border: 1px solid #30363d;
    border-radius: 6px;
    padding: 6px 16px;
    font-family: "Microsoft YaHei";
    font-size: 12px;
    min-width: 70px;
}
QMessageBox QPushButton:hover {
    background-color: #30363d;
    border-color: #58a6ff;
}
"""
