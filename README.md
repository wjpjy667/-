# 历史粘贴板

Windows 剪贴板历史管理工具，后台自动记录文字和图片，支持搜索、星标、置顶、备注。

## 功能

- **自动记录**：后台监听剪贴板，记录所有复制的文字和图片
- **星标保护**：重要内容加星标，永不过期清理，可添加备注
- **搜索过滤**：实时搜索历史记录和备注内容
- **置顶管理**：常用内容置顶显示
- **保留天数**：可设 1/3/5 天自动清理非星标记录
- **系统托盘**：关闭窗口即隐藏到托盘，后台持续运行
- **开机自启**：右键托盘菜单一键开关

## 运行

### 方式一：直接运行（需 Python 3.9+）

```bash
pip install PySide6
python main.py
```

### 方式二：下载 EXE

从 [Releases](../../releases) 页面下载 `历史粘贴板_Setup.exe` 安装包。

## 技术栈

- Python 3 + PySide6
- SQLite 存储
- PyInstaller 打包
- NSIS 安装包

## 项目结构

```
├── main.py               # 程序入口
├── clipboard_monitor.py  # 剪贴板监听
├── storage.py            # 数据存储
├── ui/
│   ├── main_window.py    # 主窗口
│   ├── card_widget.py    # 卡片组件
│   ├── card_list.py      # 卡片列表
│   └── styles.py         # 样式表
├── docs/                 # 开发文档
└── dev-log/              # 开发日志
```
