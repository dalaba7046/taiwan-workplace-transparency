"""
Created: 2026-05-17
Author: Johnny Liu
Description: 公司資料 app 測試。

Development Notes:
- 未來測試 Company model、搜尋正規化與 admin 顯示。
- 公司測試要確保資料支援評論、薪資與面試經驗彙整。
- 不測黑名單或情緒化排行，因為那不是產品方向。
"""
from django.contrib import admin
from django.test import SimpleTestCase, TestCase

from .admin import CompanyAdmin
from .models import Company


class CompanyModelTests(TestCase):
    def test_string_representation_uses_company_name(self):
        company = Company.objects.create(
            name="Taiwan Test Company",
            normalized_name="taiwan-test-company",
        )

        self.assertEqual(str(company), "Taiwan Test Company")

    def test_default_ordering_uses_name(self):
        Company.objects.create(
            name="Beta Company",
            normalized_name="beta-company",
        )
        Company.objects.create(
            name="Alpha Company",
            normalized_name="alpha-company",
        )

        companies = list(Company.objects.values_list("name", flat=True))

        self.assertEqual(companies, ["Alpha Company", "Beta Company"])

    def test_normalized_name_is_stored_for_search_and_deduplication(self):
        company = Company.objects.create(
            name="台灣測試公司",
            normalized_name="taiwan-test-company",
        )

        self.assertEqual(company.normalized_name, "taiwan-test-company")


class CompanyAdminTests(SimpleTestCase):
    def test_search_fields_include_normalized_name(self):
        model_admin = CompanyAdmin(Company, admin.site)

        self.assertIn("normalized_name", model_admin.search_fields)

    def test_timestamps_are_readonly(self):
        model_admin = CompanyAdmin(Company, admin.site)

        self.assertIn("created_at", model_admin.readonly_fields)
        self.assertIn("updated_at", model_admin.readonly_fields)
