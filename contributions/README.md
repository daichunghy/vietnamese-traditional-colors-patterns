# Đóng góp bảng màu / Contribute a palette

Bạn không cần biết lập trình. Nếu đã có nguồn đáng tin cậy và 2-5 mã HEX,
hãy dành khoảng 10 phút để điền bảng. Thời gian nghiên cứu và phản biện
nguồn có thể lâu hơn.

1. Mở [mẫu CSV](palette-template.csv) hoặc
   [ví dụ đã điền](examples/dong-ho-material-study.csv). Tải về, mở bằng
   Excel, Google Sheets hoặc LibreOffice. Giữ nguyên hàng tiêu đề.
2. Mỗi dòng là một màu. Chọn một nhóm có sẵn; điền đủ các cột bên dưới.
   Nguồn phải chỉ rõ điều nó thực sự chứng minh. Không chép văn bản,
   ảnh hoặc họa tiết từ nguồn. Mã HEX tự chọn chỉ là minh họa số.
3. Lưu dạng CSV UTF-8 (dấu phẩy, không phải dấu chấm phẩy). Đặt tên
   bảng màu mới bằng chữ thường không dấu, ví dụ
   `dong-ho-vat-lieu-cua-toi.csv`. Một bảng màu mỗi tệp.
4. Nếu không dùng dòng lệnh, vào [thư mục đề xuất](palettes/README.md),
   mở thư mục cha trên GitHub, chọn **Add file / Upload files**,
   tải CSV lên nhánh mới và mở pull request. Không cần sửa JSON, CSS
   hoặc các tệp xuất khác. Kiểm tra **Checks** của PR; thông báo lỗi
   chỉ rõ dòng/cột để sửa. Nếu không có quyền ghi, fork rồi mở PR.
5. Nếu có Python 3, từ thư mục gốc repo chạy một lệnh:

   ```bash
   python3 scripts/check_palette.py contributions/examples/dong-ho-material-study.csv --out palette-preview
   ```

   Thay đường dẫn ví dụ bằng CSV của bạn. Bỏ `--out palette-preview`
   nếu chỉ muốn kiểm tra. Thư mục xuất phải chưa tồn tại. Không cần
   cài thư viện hay API key. Không commit thư mục xuất.

## Các cột / Fields

| Cột | Nội dung |
| --- | --- |
| group | Một trong dong-ho, son-mai, gom, lua-ao-dai, hoa-tiet (giống nhau trong cả tệp). |
| color_id | Mã màu riêng trong bảng: chữ thường không dấu, số, gạch nối; ví dụ do-am. |
| name_vi | Tên tiếng Việt có dấu. |
| name_en | Tên tiếng Anh. |
| hex | Sáu chữ số HEX, ví dụ #B84D35. |
| source_url | Link HTTPS trực tiếp tới tài liệu/hiện vật. |
| source_credit | Tác giả hoặc cơ quan, tên tài liệu, năm/trang nếu có. |
| source_claim | Tóm tắt bằng lời của bạn điều nguồn hỗ trợ, không suy diễn công thức. |
| value_note | Cách chọn màu và giới hạn: ví dụ tự chọn, không đo hiện vật. |
| contributor | Tên hoặc bút danh người đóng góp để ghi công. |
| rights | original-mit: bạn tạo các mã màu và nội dung, đồng ý phát hành theo MIT của repo. |

Mỗi bảng phải có ít nhất một màu; không lặp ID hay HEX trong cùng bảng.
Có thể dùng cùng nguồn cho nhiều dòng. Một nguồn có thể hỗ trợ tên vật
liệu nhưng không xác nhận giá trị HEX. Công cụ không xác minh nội dung
website, lịch sử, danh tính hay bản quyền; người duyệt vẫn cần mở nguồn.

## Ví dụ và quyền sử dụng

[Đông Hồ: nghiên cứu vật liệu](examples/dong-ho-material-study.csv)
là bảng minh họa do dự án tự chọn màu số và viết tóm tắt bằng lời riêng.
Nguồn ngữ cảnh: Bảo tàng Lịch sử quốc gia, bài nghiên cứu năm 2016 đã
được ghi trong [danh mục nguồn](../research/sources.json). Bài không
cung cấp giá trị HEX. Không có ảnh, đoạn trích hoặc họa tiết của bên thứ
ba. Chỉ nội dung mới do dự án tạo được cung cấp theo [MIT](../LICENSE);
nguồn bảo tàng vẫn thuộc quyền của chủ sở hữu.

**Mã kỹ thuật không phải tên vật liệu.** Dòng `vang-am` trong CSV là màu
minh họa mới; mã CSS xem trước của nó là `--dong-ho-material-study-vang-am`.
Trong bảng màu đã duyệt, [CSS Đông Hồ](../tokens/groups/dong-ho.css) giữ mã cũ
`--dong-ho-vang-nghe` vì [ví dụ poster](../examples/dong-ho-poster.html) đang
dùng mã này. Nhãn của màu đó là **Vàng hoa hòe**. Đừng dựa vào tên mã để ghi
nguồn là nghệ hoặc để khẳng định giá trị HEX; hãy ghi đúng điều tài liệu nêu.

**IDs are not material names.** The legacy CSS identifier is kept for
compatibility. Use the cited material name in attribution, and keep the
proposal key and its unverified HEX separate from the curated token.

## Preview and review

The checker validates the CSV, then can produce three independent preview
files: `palette.css` (CSS custom properties), `palette.json`
(DTCG 2025.10) and `palette.gpl` (GIMP). The DTCG extension keeps source
credit, contributor, rights and the context-source URL distinct from
HEX evidence; all HEX values are unverified digital approximations.
No canonical files, gallery or Pages settings are modified.

Reviewers must check the source, its scope, attribution and rights before
integrating a proposal. For integration into the curated archive, use the
existing [contributor rules](../CONTRIBUTING.md) and both repository
validators. A green check is not a historical or copyright endorsement.
