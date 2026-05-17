"""
Created: 2026-05-17
Author: Taiwan Workplace Transparency contributors
Description: 帳號 app 測試。

Development Notes:
- 先保留專案 smoke test，確認 Django 設定可載入。
- 未來補角色權限、匿名性與登入流程測試。
- 權限測試要覆蓋雇主不可取得投稿者身分。
"""
from django.test import SimpleTestCase


class ProjectSmokeTests(SimpleTestCase):
    def test_django_project_loads(self):
        self.assertTrue(True)
