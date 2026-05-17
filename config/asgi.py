"""
Created: 2026-05-17
Author: Taiwan Workplace Transparency contributors
Description: ASGI 應用程式入口。

Development Notes:
- 目前先維持 Django 預設 ASGI 設定。
- 需要 async 或 websocket 能力時，再評估是否真的屬於 MVP。
- 不在這裡放業務邏輯或審核規則。
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_asgi_application()
