#!/usr/bin/env python
"""
Created: 2026-05-17
Author: Taiwan Workplace Transparency contributors
Description: Django 專案管理指令入口。

Development Notes:
- 透過 uv 執行 Django 管理指令，不直接使用全域 Python。
- 保持這個檔案接近 Django 預設內容，避免在入口放產品邏輯。
- 需要新增指令時，優先建立 Django management command。
"""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
