"""
Created: 2026-05-17
Author: Taiwan Workplace Transparency contributors
Description: 審核規則與審核流程測試。

Development Notes:
- 優先測 PII、自然人姓名、誹謗風險詞與機密資訊 flags。
- 自動規則只產生 flags，不直接永久拒絕或公開內容。
- 審核事件測試要確認理由、狀態與時間紀錄被保存。
"""
