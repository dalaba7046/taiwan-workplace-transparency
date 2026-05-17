"""
Created: 2026-05-17
Author: Johnny Liu
Description: 公司資料模型。

Development Notes:
- 先建立 Company，再讓評論、薪資、工時與面試經驗掛上來。
- 保留顯示名稱與搜尋用正規化名稱，避免搜尋邏輯污染 UI。
- 公司資料是結構化決策資料，不是黑名單項目。
"""

from django.db import models


class Company(models.Model):
    """
    公司主資料。

    Business Rules:
    - Company 是平台的核心錨點，評論、面試、薪資與工時資料都會掛在公司底下。
    - 公司頁面應呈現結構化求職資訊，不應變成黑名單或情緒化排行。
    - 顯示名稱與搜尋用正規化名稱要分開，避免為了搜尋方便污染前台呈現。
    """

    # 前台顯示名稱：保留公司正式或使用者可理解的名稱。
    name = models.CharField(max_length=255)

    # 搜尋與去重用名稱：未來可集中處理空白、大小寫、全半形與別名差異。
    normalized_name = models.CharField(max_length=255, db_index=True)

    # 產業資訊：協助求職者篩選與比較，但不應作為負面排行依據。
    industry = models.CharField(max_length=120, blank=True)

    # 地點資訊：提供求職決策脈絡，MVP 先保留文字欄位避免過早設計地理模型。
    location = models.CharField(max_length=120, blank=True)

    # 官方網站：未來可輔助公司驗證與認領流程，MVP 階段不強制填寫。
    website = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name
