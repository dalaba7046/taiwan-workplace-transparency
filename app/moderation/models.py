"""
Created: 2026-05-17
Author: Johnny Liu
Description: 審核案件、審核事件與風險 flags 資料模型。

Development Notes:
- 審核模型要保存原始內容、公開內容、狀態、理由與時間紀錄。
- 自動規則產生 flags，最終決策由審核流程處理。
- 不要讓審核資料直接暴露到公開頁面。
"""

# TODO: 規劃 ModerationCase model，但先不要實作狀態轉移邏輯。
# 需要先決定：
# - target_type 與 target_id 是否足夠，或是否需要更嚴格的關聯模型。
# - pending_review、approved、approved_with_redactions、rejected、escalated 的轉移規則。
# - 哪些狀態會影響公開頁可見性。

# TODO: 規劃 ModerationEvent model。
# 每次審核動作都應保存操作者、時間、理由與狀態變更。
# 不要讓未來實作可以無痕改寫審核歷史。

# TODO: 規劃 automated flags 的儲存格式。
# 自動偵測只提供風險提示，不應直接永久拒絕或公開使用者內容。
# PII、誹謗風險、機密資訊與低品質偵測規則需要人工確認後再定版。
