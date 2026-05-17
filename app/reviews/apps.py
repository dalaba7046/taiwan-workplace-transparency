"""
Created: 2026-05-17
Author: Taiwan Workplace Transparency contributors
Description: 職場評論與面試經驗 app 設定。

Development Notes:
- Review 必須區分原始投稿與公開淨化內容。
- 所有使用者產生內容公開前都要經過審核狀態控管。
- 表單應引導具體經驗，避免八卦、辱罵與未驗證指控。
"""
from django.apps import AppConfig


class ReviewsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app.reviews'
