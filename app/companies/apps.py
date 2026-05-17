"""
Created: 2026-05-17
Author: Taiwan Workplace Transparency contributors
Description: 公司資料 app 設定。

Development Notes:
- Company 是 Review、Interview、Salary 與 Report 的根資料。
- 先把公司資料模型做穩，再往評論與審核流程延伸。
- 公司頁應呈現結構化資訊，不做黑名單或情緒化排行。
"""
from django.apps import AppConfig


class CompaniesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app.companies'
