"""
Created: 2026-05-17
Author: Taiwan Workplace Transparency contributors
Description: 公司資料 Django Admin 設定。

Development Notes:
- 第一階段讓管理員可建立、搜尋與整理公司資料。
- Admin 欄位要協助審核與資料清理，不做行銷後台。
- 公司資料要支援後續評論、薪資與面試經驗彙整。
"""

from django.contrib import admin
from .models import Company

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    # Start with boring admin ergonomics: searchable, filterable, auditable.
    list_display = ("name", "industry", "location", "website")
    search_fields = ("name", "industry", "location")
    list_filter = ("industry", "location")
    readonly_fields = ("created_at", "updated_at")
