"""
Created: 2026-05-17
Author: Taiwan Workplace Transparency contributors
Description: 檢舉與爭議處理 app 設定。

Development Notes:
- Report 應鎖定具體句子或欄位，不預設刪除整個公司頁。
- 公司可以提出回應與檢舉，但不能付費移除合法負評。
- 檢舉資料可能敏感，公開頁不得洩漏檢舉者或審核內註。
"""
from django.apps import AppConfig


class ReportsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app.reports'
