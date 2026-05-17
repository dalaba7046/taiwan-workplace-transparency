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
    # Keep the display name as submitted, but search using a normalized copy.
    name = models.CharField(max_length=255)
    normalized_name = models.CharField(max_length=255, db_index=True)

    # Optional profile fields for early company pages.
    industry = models.CharField(max_length=120, blank=True)
    location = models.CharField(max_length=120, blank=True)
    website = models.URLField(blank=True)


    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name
