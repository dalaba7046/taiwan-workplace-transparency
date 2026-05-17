"""
Created: 2026-05-17
Author: Taiwan Workplace Transparency contributors
Description: WSGI 應用程式入口。

Development Notes:
- 目前先維持 Django 預設 WSGI 設定。
- 部署設定應透過環境變數管理，不在此檔硬編正式設定。
- 不在這裡放產品流程、資料存取或審核邏輯。
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_wsgi_application()
