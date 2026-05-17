"""
Created: 2026-05-17
Author: Taiwan Workplace Transparency contributors
Description: 內容審核 app 設定。

Development Notes:
- 審核流程是產品安全邊界，不是附加功能。
- 自動檢查只產生 flags，不應直接永久拒絕或公開內容。
- 審核決策要保留理由、時間與操作者紀錄。
"""
from django.apps import AppConfig


class ModerationConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app.moderation'
