# 技术规格 — 历史粘贴板

## 技术栈

| 层级 | 技术 | 版本要求 |
|------|------|----------|
| 语言 | Python | ≥ 3.9 |
| GUI | PySide6 | ≥ 6.5.0 |
| 数据库 | SQLite | 3 (Python 内置) |
| 图片处理 | Pillow (PIL) | ≥ 10.0 |
| 打包 | PyInstaller | ≥ 6.0 |

## 项目结构

```
D:\桌面\历史粘贴\
├── CLAUDE.md
├── docs/
│   ├── requirements.md
│   ├── technical-spec.md
│   ├── design-spec.md
│   └── implementation-steps.md
├── dev-log/
│   └── YYYY-MM-DD.md
├── main.py
├── clipboard_monitor.py
├── storage.py
├── ui/
│   ├── __init__.py
│   ├── main_window.py
│   ├── card_widget.py
│   ├── card_list.py
│   └── styles.py
├── images/
└── requirements.txt
```

## 数据库设计

### 表 clipboard_history

| 列名 | 类型 | 说明 |
|------|------|------|
| id | INTEGER PK AUTOINCREMENT | 主键 |
| type | TEXT NOT NULL | 'text' 或 'image' |
| content | TEXT | type=text 时存储文字内容 |
| image_path | TEXT | type=image 时存储图片文件名 |
| preview | TEXT | 用于卡片显示的预览文本 |
| created_at | TEXT NOT NULL | ISO 8601 时间戳 |
| is_pinned | INTEGER DEFAULT 0 | 0=未置顶, 1=已置顶 |

### 索引

- `idx_created_at` ON clipboard_history(created_at DESC)
- `idx_is_pinned` ON clipboard_history(is_pinned)

## 模块接口

### ClipboardMonitor

```python
class ClipboardMonitor(QObject):
    new_content = Signal(str, object)
    # type: 'text' | 'image'
    # data: str (for text) | QImage (for image)

    def start(self) -> None
    def stop(self) -> None
```

### ClipboardStorage

```python
class ClipboardStorage:
    def __init__(self, db_path: str, image_dir: str)
    def add_entry(self, type: str, content: str = None, image_path: str = None) -> int
    def get_entries(self, search: str = "", days: int = 3) -> list[dict]
    def toggle_pin(self, entry_id: int) -> bool
    def delete_entry(self, entry_id: int) -> bool
    def cleanup_old(self, days: int) -> int  # 返回删除数量
```

## 关键算法

### 剪贴板去重
对剪贴板内容计算 MD5 哈希，与上一次记录的哈希比较，相同则跳过。

### 相对时间显示
```python
def relative_time(iso_str: str) -> str:
    # "刚刚" (< 1分钟)
    # "X分钟前" (1-59分钟)
    # "X小时前" (1-23小时)
    # "昨天 HH:MM"
    # "MM-DD HH:MM" (更早)
```

### 清理策略
- 程序启动时清理一次过期记录
- 切换保留天数时立即清理
- 使用 `created_at < datetime.now() - timedelta(days=N)` 筛选过期记录
