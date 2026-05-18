# CLAUDE.md — 历史粘贴板项目指引

## 项目简介

Windows 剪贴板历史管理桌面应用。后台监听剪贴板，记录文字和图片，提供查看/搜索/置顶/删除/复制功能。

## 标准文件索引

| 文件 | 路径 | 用途 |
|------|------|------|
| 需求文档 | [docs/requirements.md](docs/requirements.md) | 功能和用户需求定义 |
| 技术规格 | [docs/technical-spec.md](docs/technical-spec.md) | 技术栈、数据库、接口定义 |
| 设计规范 | [docs/design-spec.md](docs/design-spec.md) | UI 配色、尺寸、交互规范 |
| 执行计划 | [docs/implementation-steps.md](docs/implementation-steps.md) | 分阶段执行清单 |
| 开发日志 | [dev-log/](dev-log/) | 每日开发记录 |

## 工作约定

1. **分阶段推进**：严格按照 implementation-steps.md 的阶段顺序开发，每阶段完成后验证再继续
2. **开发日志**：每次修改代码后，自动在 `dev-log/YYYY-MM-DD.md` 中追加当日的完成事项和待办事项
3. **代码风格**：
   - 模块单一职责，每个文件不超过 300 行
   - 类名用 PascalCase，函数和变量用 snake_case
   - UI 和逻辑分离：ui/ 目录只放界面代码
4. **中文界面**：所有用户可见文字使用中文
5. **安全**：不记录密码管理器等敏感应用的剪贴板（后续迭代）
6. **运行命令**：`python main.py`

## 依赖

- Python ≥ 3.9
- PySide6 ≥ 6.5.0

安装：`pip install -r requirements.txt`
