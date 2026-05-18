import os
import sys

from PySide6.QtGui import QAction, QIcon
from PySide6.QtNetwork import QLocalServer, QLocalSocket
from PySide6.QtWidgets import QApplication, QMenu, QMessageBox, QSystemTrayIcon

from clipboard_monitor import ClipboardMonitor
from storage import ClipboardStorage
from ui.main_window import MainWindow

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STARTUP_DIR = os.path.join(
    os.environ.get("APPDATA", ""),
    "Microsoft", "Windows", "Start Menu", "Programs", "Startup",
)
STARTUP_FILE = os.path.join(STARTUP_DIR, "ClipboardHistory.vbs")
SERVER_NAME = "ClipboardHistoryServer"


def _check_existing_instance():
    socket = QLocalSocket()
    socket.connectToServer(SERVER_NAME)
    if socket.waitForConnected(500):
        socket.write(b"show")
        socket.waitForBytesWritten(500)
        socket.close()
        return True
    return False


def main():
    if _check_existing_instance():
        sys.exit(0)

    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    server = QLocalServer()
    server.listen(SERVER_NAME)

    storage = ClipboardStorage(
        db_path=os.path.join(BASE_DIR, "clipboard.db"),
        image_dir=os.path.join(BASE_DIR, "images"),
    )
    storage.cleanup_old(days=3)

    window = MainWindow(storage)

    server.newConnection.connect(lambda: _handle_second_instance(server, window))

    monitor = ClipboardMonitor(app, image_dir=storage.image_dir)

    def on_new_content(type, data):
        if type == "text":
            storage.add_entry(
                type="text", content=data["content"], preview=data["preview"]
            )
        elif type == "image":
            storage.add_entry(
                type="image", image_path=data["image_path"], preview="[图片]"
            )
        if window.isVisible():
            window.refresh()

    monitor.new_content.connect(on_new_content)
    monitor.start()

    tray = _create_tray(app, window)
    tray.show()

    if "--minimized" not in sys.argv:
        window.show()

    sys.exit(app.exec())


def _create_tray(app, window):
    icon = _make_tray_icon()
    tray = QSystemTrayIcon(icon, app)
    tray.setToolTip("历史粘贴板")

    tray.activated.connect(lambda reason: _on_tray_activate(reason, window))

    menu = QMenu()
    show_action = QAction("显示主窗口")
    show_action.triggered.connect(window.show)
    menu.addAction(show_action)

    menu.addSeparator()

    auto_action = QAction("开机自启")
    auto_action.setCheckable(True)
    auto_action.setChecked(_is_autostart_enabled())
    auto_action.triggered.connect(
        lambda checked: _setup_autostart() if checked else _remove_autostart()
    )
    menu.addAction(auto_action)

    menu.addSeparator()

    quit_action = QAction("退出")
    quit_action.triggered.connect(lambda: _quit_app(app, window))
    menu.addAction(quit_action)

    tray.setContextMenu(menu)
    return tray


def _make_tray_icon():
    size = 64
    from PySide6.QtCore import Qt
    from PySide6.QtGui import QPainter, QPen, QColor, QPixmap

    pix = QPixmap(size, size)
    pix.fill(Qt.transparent)

    p = QPainter(pix)
    p.setRenderHint(QPainter.Antialiasing)

    pen = QPen(QColor("#555555"))
    pen.setWidthF(3)
    p.setPen(pen)
    p.setBrush(QColor("#F5F5F5"))

    p.drawRoundedRect(14, 10, 36, 44, 6, 6)

    p.setPen(QColor("#AAAAAA"))
    p.setBrush(Qt.NoBrush)
    p.drawLine(22, 26, 42, 26)
    p.drawLine(22, 34, 38, 34)
    p.drawLine(22, 42, 40, 42)

    p.end()
    return QIcon(pix)


def _handle_second_instance(server, window):
    conn = server.nextPendingConnection()
    if conn and conn.waitForReadyRead(500):
        conn.readAll()
    conn.close()
    window.show()
    window.activateWindow()
    window.refresh()


def _on_tray_activate(reason, window):
    from PySide6.QtWidgets import QSystemTrayIcon

    if reason == QSystemTrayIcon.ActivationReason.Trigger:
        if window.isVisible():
            window.hide()
        else:
            window.show()
            window.activateWindow()
            window.refresh()


def _quit_app(app, window):
    reply = QMessageBox.question(
        window, "确认退出", "确定要退出历史粘贴板吗？\n退出后将停止记录剪贴板内容。",
        QMessageBox.Yes | QMessageBox.No,
        QMessageBox.No,
    )
    if reply == QMessageBox.Yes:
        app.quit()


def _setup_autostart():
    if getattr(sys, "frozen", False):
        cmd = f'"{os.path.join(BASE_DIR, "历史粘贴板.exe")}" --minimized'
    else:
        pythonw = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
        cmd = f'"{pythonw}" "{os.path.join(BASE_DIR, "main.py")}" --minimized'
    vbs = f'CreateObject("WScript.Shell").Run "{cmd}", 0, False'
    os.makedirs(STARTUP_DIR, exist_ok=True)
    with open(STARTUP_FILE, "w", encoding="utf-8") as f:
        f.write(vbs)


def _remove_autostart():
    if os.path.exists(STARTUP_FILE):
        os.remove(STARTUP_FILE)


def _is_autostart_enabled():
    return os.path.exists(STARTUP_FILE)


if __name__ == "__main__":
    main()
