"""
Created: 2026-05-17
Author: Johnny Liu
Description: 使用者與公司檢舉資料模型。

Development Notes:
- 檢舉應對應具體內容、欄位或句子。
- Report 是審核流程輸入，不是自動刪文機制。
- 保護檢舉者、投稿者與內部審核紀錄。
"""

# TODO: 規劃 Report model，但先不要實作自動下架規則。
# 需要先決定：
# - 檢舉是否必須指向具體句子或欄位。
# - 公司檢舉後是否暫時隱藏片段，以及隱藏條件與期限。
# - reporter 身分、投稿者身分與公司身分的可見性邊界。

# TODO: 規劃 company response 與 report 的關係。
# 公司可以回應與提出爭議，但不能透過一般產品功能識別匿名投稿者。
# 公司也不能付費刪除合法但負面的評論。
