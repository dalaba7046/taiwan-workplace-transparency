"""
Created: 2026-05-17
Author: Johnny Liu
Description: 職場評論、面試經驗、薪資與工時資料模型。

Development Notes:
- 所有公開內容都要受到 moderation_status 控制。
- 原始投稿與公開淨化內容必須分開保存。
- 模型設計要鼓勵結構化、可比較的求職資訊。
"""

# TODO: 規劃 Review model，但先不要實作完整欄位。
# 需要先決定：
# - 投稿預設狀態是否固定為 pending_review。
# - original_content 與 public_content 的欄位責任與保留期限。
# - approved 與 approved_with_redactions 的公開查詢邊界。

# TODO: 規劃 InterviewExperience model。
# 需要先決定面試流程、難度、溝通品質與 offer 結果的結構化欄位。
# 避免讓面試經驗變成針對個別 HR 或面試官的評論。

# TODO: 規劃 SalaryEntry model。
# 需要先決定薪資區間公開門檻，避免少量資料暴露投稿者身份。
# 薪資資料應以職務與區間呈現，不做可回推個人的精細揭露。

# TODO: 規劃 WorkConditionEntry model。
# 需要先決定工時、加班頻率、遠端工作與福利標籤的結構化方式。
# 欄位設計應支援比較，但不鼓勵情緒化控訴。
