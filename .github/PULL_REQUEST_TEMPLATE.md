## Tóm tắt / Summary

- Loại thay đổi / Change type:
  - [ ] Đề xuất bảng màu CSV trong `contributions/palettes/` (không cần sửa JSON/CSS)
  - [ ] Cập nhật nhóm màu trong `groups/` kèm nguồn xác minh
  - [ ] Tài liệu, gallery hoặc script
- Issue liên quan / Related issue:

## Nguồn và độ tin cậy / Sources & evidence

- Đường dẫn nguồn trực tiếp (nếu đổi màu/mô tả):
- Giải thích ngắn nguồn chứng minh điều gì và giới hạn (nếu là `approximate` hoặc `observed`):

## Kiểm tra trước khi gửi / Checks

- [ ] Với CSV đề xuất: đã chạy `python3 scripts/check_palette.py <file>.csv` (hoặc đợi CI **Checks**).
- [ ] Với thay đổi `groups/` hoặc `tokens/`: đã chạy `python3 scripts/validate.py`, `python3 scripts/validate_tokens.py`, `python3 scripts/check_palette.py --all`.
- [ ] Giữ nguyên trạng thái `unverified` cho mục chưa có nguồn đủ rõ.
- [ ] Tên tiếng Việt đầy đủ dấu, giữ đúng bối cảnh văn hóa.
