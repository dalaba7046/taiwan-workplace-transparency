"""
Created: 2026-05-17
Author: Johnny Liu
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
    # 第一版 Admin 只提供資料整理能力，不做公司聲譽控制或付費下架入口。
    list_display = ("name", "industry", "location", "website")

    # 搜尋支援公司名稱與基本結構化欄位，避免管理員只能靠人工翻找。
    search_fields = ("name", "normalized_name", "industry", "location")

    # 篩選用於資料清理與審核輔助，不用來製造公開排行。
    list_filter = ("industry", "location")

    # 時間欄位是稽核脈絡，避免在 Admin 中被手動改寫。
    readonly_fields = ("created_at", "updated_at")
