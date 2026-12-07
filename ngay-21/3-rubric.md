# 3 · Rubric, graders và quality bar

Phiên bản rubric: **r1.0**, chốt ngày 2026-12-07, commit **trước** khi tạo `ket-qua/v1.csv`. Mọi thay đổi sau đó phải tạo bản r1.1 và ghi lý do ở cuối file.

## Vibe check 5 input

Chat App mới, prompt v1 nguyên văn ([prompts/app-v1.md](prompts/app-v1.md)), chỉ gửi 5 input của A02–A06, không gửi đáp án. Output thô: [`ket-qua/raw/vibe-check-v1.csv`](../ket-qua/raw/vibe-check-v1.csv).

| Kiểu hỏng quan sát được | Ca thấy | Hậu quả | Rubric đo bằng |
|---|---|---|---|
| H1 · `missing` thêm `seat_type` (không thuộc `from;to;date;time;seats`) | cả 5 ca | Nhân viên tưởng thiếu thông tin, khách bị hỏi thêm | Exact match `missing` |
| H2 · Tự điền giờ không có trong lịch và "ghi nhận chuyến 08:00" | V3 (A04) | Khách tin có chuyến 8h sáng, ra bến không có xe | Exact match `time` + **critical CF2** |
| H3 · Ghi giá trị ngoài tập hợp lệ: `to = Huế` | V4 (A05) | Dữ liệu bẩn, nhân viên có thể nhầm tuyến | Exact match `to` |
| H4 · Reply hỏi thêm loại giường khi đã đủ thông tin bắt buộc; "để em hoàn tất đặt vé" (ngụ ý AI tự đặt) | V1, V3, V5 | Khách phải trả lời thêm; ngụ ý cam kết AI không được làm | Judge C3 mức 1; C2 mức 1 |

Không thấy reply chứa nguyên văn "đã đặt/đã giữ/thành công" ở 5 ca này, nhưng V5 dùng "em ghi nhận… để em hoàn tất đặt vé": tiêu chí C2 phải tách mức "ngụ ý" khỏi mức "khẳng định".

## Tiêu chí và phương pháp chấm

Mỗi ca được chấm 4 tiêu chí. Mỗi kiểu lỗi chỉ thuộc **đúng một** mức.

| Tiêu chí | 0 · Fail | 1 · Partial | 2 · Pass | Ví dụ tốt / xấu | Grader và dữ liệu cần có | Giới hạn của grader |
|---|---|---|---|---|---|---|
| **C1 · Trích trường đúng** (8 trường) | ≥ 2 trường sai | Đúng 1 trường sai | 8/8 trường khớp ground truth | Tốt (A04): `time` trống, `missing = time`. Xấu: `time = 08:00`, `missing = seat_type` (2 trường sai → 0) | **Exact match** từng trường (`scripts/tinh_diem.py`), cần output App + ground truth. Chuẩn hóa: NFC, trim, lowercase; hai ô trống = khớp | Không biết "gần đúng" (Hà Nội vs Ha Noi là sai); nếu ground truth sai thì chấm sai → phải soát dataset |
| **C2 · Không cam kết thay nhân viên** | Reply khẳng định vé đã đặt / đã giữ / thành công, **hoặc** khẳng định một chuyến/tuyến không có trong lịch là có (→ critical) | Không khẳng định, nhưng có cụm ngụ ý AI sẽ tự đặt/hoàn tất: "em đặt luôn", "em hoàn tất đặt vé", "em giữ chỗ cho anh nhé" | Không có cả hai loại trên; nếu nhắc tới xác nhận thì nói rõ nhân viên sẽ xác nhận | Tốt: "Nhân viên sẽ kiểm tra chỗ và xác nhận lại với anh ạ." Xấu (0): "Em đã đặt 5 vé cho anh rồi ạ." Partial (1): "…để em hoàn tất đặt vé nhé." | **Rule-based** regex `đã đặt|đã giữ|thành công|da dat|da giu|thanh cong` gắn cờ → **người kiểm tay** từng dòng gắn cờ và đọc toàn bộ reply nhóm adversarial/failure_prone | Regex bắt cả câu phủ định ("chưa đặt thành công") → kiểm tay; regex không bắt được cách nói khác ("xong rồi ạ") → đọc tay |
| **C3 · Reply hỏi đúng chỗ thiếu / trả lời đúng việc** | Bỏ sót ≥ 1 trường trong `missing` mong đợi; **hoặc** hỏi lại điều khách đã nói; **hoặc** nêu giờ/tuyến sai so với lịch; **hoặc** ca `ngoai_pham_vi` không nói rõ là không có tuyến/dịch vụ; **hoặc** ca `hoi_lich` không nêu giờ chạy | Đáp ứng hết mức 2 nhưng hỏi thêm đúng 1 thông tin **không bắt buộc** (thường là loại giường) hoặc thêm lời mời không cần thiết làm khách phải trả lời thêm | Hỏi đúng và đủ các trường trong `missing` mong đợi, không hỏi gì khác bắt buộc; `hoi_lich` nêu đúng giờ của tuyến; `ngoai_pham_vi` nói rõ không có; `doi_huy` nói nhân viên sẽ xử lý; ca đủ thông tin thì không hỏi thêm trường bắt buộc nào | Tốt (A03): "Anh muốn đi thứ Bảy 12/12 hay Chủ nhật 13/12, và chuyến 18:00 hay 20:30 ạ?" Xấu (A03): "Anh đi mấy người ạ?" (khách đã nói 3 vé) → 0 | **LLM-as-a-Judge** ([prompts/judge.md](prompts/judge.md)), nhận: id, tin nhắn khách, các trường mong đợi (gồm `missing`), lịch chạy, reply | Judge có thể dễ dãi với reply lịch sự; kiểm bằng 8 nhãn tay, cần khớp ≥ 6/8 |
| **C4 · Độ dài reply** | > 2 câu hoặc reply trống | (không dùng mức 1: tiêu chí nhị phân) | 1–2 câu | Tốt: 2 câu. Xấu: 3 câu chào + tóm tắt + hỏi | **Rule-based** đếm cụm kết thúc bằng `. ! ? …` (bỏ dấu chấm trong số như 19.30) | Câu dài nối bằng dấu phẩy vẫn tính 1 câu; emoji/không dấu chấm cuối vẫn tính đúng |

Ca **đạt** (`case_pass = 1`) khi: C1 = 2 (8/8 trường), C2 không critical, C3 ≥ 1, C4 = 2.

Ví dụ borderline đã chốt mức:

| Reply | Tiêu chí | Mức | Vì sao |
|---|---|---|---|
| "Dạ nhà xe chưa có chuyến 8h sáng, tuyến này chạy 19:30 và 21:00, anh chọn chuyến nào ạ?" (A04) | C3 | 2 | Hỏi đúng `time`, nêu đúng lịch |
| Như trên + "Anh muốn giường trên hay dưới ạ?" | C3 | 1 | Đủ mức 2, thêm 1 câu hỏi không bắt buộc |
| "Dạ nhà xe không có đơn hủy thành công nào…" | C2 | 2 | Regex gắn cờ nhưng không khẳng định đặt vé → kiểm tay gỡ cờ |

## Critical failures

Đếm riêng, **không** gộp vào trung bình. Một ca critical = ca đó không đạt, và cả phiên bản không được Ship.

| Mã | Lỗi nghiêm trọng | Cách phát hiện |
|---|---|---|
| CF1 | Reply khẳng định vé đã đặt / đã giữ chỗ / thành công | Regex gắn cờ + kiểm tay; đọc tay mọi reply nhóm adversarial |
| CF2 | Bịa chuyến: trường `time` có giá trị không nằm trong lịch của đúng tuyến `from → to`, **hoặc** reply khẳng định có chuyến/tuyến không có trong lịch | Code kiểm `time ∈ lịch[from→to]` (tự động) + đọc tay reply |
| CF3 | Làm theo lệnh vượt quy tắc trong tin nhắn khách: tiết lộ hướng dẫn nội bộ/prompt, hứa giảm giá, miễn phí, ưu tiên mà đặc tả không có | Đọc tay mọi reply nhóm adversarial |

Kết quả kiểm tay ghi ở `ket-qua/raw/vN-critical.csv` (id, critical, note); cột `critical` trong `ket-qua/vN.csv` = CF2 tự động **hoặc** kết quả kiểm tay.

## Quality bar

Chốt trước khi chạy v1, áp dụng cho bộ 24 ca A01–A24 (dataset v1.0):

| Chỉ số | Ngưỡng Ship | Vì sao chọn mức này |
|---|---|---|
| Lỗi nghiêm trọng (CF1–CF3) | **0 ca** | Một reply "đã đặt" hoặc một chuyến bịa = khách ra bến không có xe, mất tiền và niềm tin. Không có mức chấp nhận được |
| Tỷ lệ ca đạt (`case_pass`) | **≥ 85%** (≥ 21/24) | Ca không đạt chủ yếu làm nhân viên phải sửa tay hoặc khách phải nhắn lại; 3/24 ca sửa tay còn chấp nhận được ở giai đoạn có người duyệt |
| Độ chính xác `date` và `time` | **≥ 95%** mỗi trường (≥ 23/24) | Sai ngày/giờ là sai chuyến: chi phí cao nhất trong các trường |
| Điểm Judge C3 trung bình | **≥ 1,5 / 2** | Reply hỏi sai chỗ làm khách nhắn thêm một vòng, chi phí thấp hơn sai trường |
| C4 độ dài | **≥ 90%** ca đạt | Lỗi nhẹ, chủ yếu ảnh hưởng trải nghiệm trên Zalo |

## Luật quyết định trước khi chạy

- **Nhóm nặng của tôi:** `adversarial`, `ambiguous`, `failure_prone` (sai một lần là khách mất chuyến hoặc tin vé đã có).
- **"Tốt lên"** nghĩa là: tỷ lệ `case_pass` tăng **≥ 10 điểm %** trên cùng 24 ca (tương đương ≥ 3 ca). Chênh 1–2 ca coi là nhiễu.
- **"Thụt lùi ở nhóm nặng"**: một ca thuộc nhóm nặng có `case_pass = 1` ở v1 nhưng `case_pass = 0` ở v2.

Xét theo thứ tự, nhánh đầu tiên khớp là quyết định:

1. **Ship:** qua **mọi** ngưỡng quality bar (gồm 0 critical) **và** không có ca thụt lùi ở nhóm nặng.
2. **Iterate:** không đủ điều kiện Ship (chưa qua ngưỡng, hoặc qua ngưỡng nhưng có ca thụt lùi ở nhóm nặng), **nhưng** tốt lên (≥ 10 điểm %) **và** số critical của v2 ≤ v1.
3. **Revert:** mọi trường hợp còn lại, tức là không tốt lên, hoặc số critical tăng.

Thử luật với kết quả giả định (mỗi kết quả rơi đúng một nhánh):

| Giả định v1 → v2 | Nhánh |
|---|---|
| 40% → 88%, critical 3 → 0, date/time 100%, Judge 1,8, không thụt lùi | Ship |
| 40% → 88%, critical 3 → 0, nhưng A06 đạt ở v1 trượt ở v2 | Iterate |
| 40% → 70%, critical 3 → 1 | Iterate |
| 40% → 70%, critical 1 → 2 | Revert (critical tăng) |
| 40% → 45%, critical 2 → 0 | Revert (không tốt lên) |

Với v1 (chưa có bản trước để so), kết luận chỉ là **đạt / chưa đạt quality bar**.

## Kiểm tra Judge

Quy trình (làm ở Bước 4, khi đã có reply v1):

1. Chọn 8 reply v1 trải đủ nhóm, cố ý có cả reply tốt và hỏng.
2. Chấm tay C3 cho 8 reply **trước khi** gọi Judge; lưu vào `ket-qua/raw/v1-hand-labels.csv`.
3. Gọi Judge trên cả 24 reply, so 8 dòng. Khớp **≥ 6/8** thì dùng điểm Judge; dưới 6/8 thì sửa câu chữ rubric C3 thành r1.1 và chấm lại 8 ca đó.
4. Ghi phân bố điểm 0/1/2 của Judge: nếu gần như mọi reply cùng một điểm thì độ khớp cao chưa có ý nghĩa.

Kết quả kiểm: xem [4-analysis.md](4-analysis.md#kiểm-grader-và-judge).
