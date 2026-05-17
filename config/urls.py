"""
Created: 2026-05-17
Author: Taiwan Workplace Transparency contributors
Description: 專案層 URL 路由設定。

Development Notes:
- MVP 初期保留 Django Admin 作為審核後台入口。
- 前台路由應依照 app 邊界拆分，不把所有 view 塞在 config。
- 新增公開頁面時，確認只顯示已通過審核的安全內容。
"""
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]
