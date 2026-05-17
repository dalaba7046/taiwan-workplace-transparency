"""
Created: 2026-05-17
Author: Taiwan Workplace Transparency contributors
Description: 使用者帳號 app 設定。

Development Notes:
- 未來處理求職者、雇主、審核員與管理員角色。
- 權限邊界要避免雇主看見匿名投稿者身分。
- 帳號模型是否客製化，需在第一個 migration 前決定。
"""
from django.apps import AppConfig


class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app.accounts'
