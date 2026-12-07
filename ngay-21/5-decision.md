# 5 · Cải thiện và quyết định

## Quyết định: **ITERATE**

v2 tốt hơn v1 rất rõ: tỷ lệ ca đạt từ 17% lên 54% (+37 điểm %), critical từ 2 xuống 1. Nhưng v2 **chưa qua** quality bar: vẫn còn 1 lỗi nghiêm trọng, 54% < 85%, `date` 67% < 95%. Theo luật đã commit ở `c9e6ec4`, kết quả rơi vào nhánh Iterate. **Không Ship v2.**

## Thay đổi và bằng chứng

Sửa prompt **một lần** ([app-v1.md](prompts/app-v1.md) → [app-v2.md](prompts/app-v2.md)). Chỉ thêm hai khối, phần còn lại giữ nguyên văn:

| Thay đổi | Nhóm lỗi nhắm tới (4-analysis.md) | Ca bằng chứng ở v1 | Giả thuyết |
|---|---|---|---|
| T1 · Thêm bảng lịch 8 chuyến + luật "time chỉ điền khi khớp lịch của đúng tuyến; không khớp thì để trống và nêu giờ có sẵn" | E2 · không có lịch → bịa giờ (critical CF2), không trả lời được câu hỏi lịch | A04, A16 (critical), A08 | Prompt v1 không có giờ chạy nên model không có dữ kiện để kiểm |
| T2 · Định nghĩa 5 trường bắt buộc `from;to;date;time;seats`, luật `missing` (chỉ `dat_ve`, đúng thứ tự, không bao giờ có `seat_type`), reply chỉ hỏi trường trong `missing` | E1 · `missing` sai schema (16/24 ca), reply hỏi thừa loại giường | A02, A03, A06, A08, A10, A12–A18, A22–A24 | Prompt v1 không định nghĩa tập trường bắt buộc |

Không sửa E3 (trích ca ngoài phạm vi) và E4 (độ dài, cụm "hoàn tất đặt vé", xin SĐT), để chênh lệch v1/v2 phản ánh đúng T1 + T2.

Điều kiện so sánh: cùng 24 ca (dataset v1.0), cùng model Claude Sonnet 5.5, cùng cách chia 3 lô × 8 ca (mỗi lô một chat mới), cùng tin nhắn lô, cùng `scripts/tinh_diem.py`, cùng prompt Judge, cùng cách kiểm tay critical.

## So sánh v1 và v2

### Theo quality bar

| Chỉ số | Ngưỡng | v1 | v2 | Đổi |
|---|---|---|---|---|
| Lỗi nghiêm trọng | 0 | 2 (A04, A16 · CF2) | **1** (A10 · CF1) | ↓ 1, nhưng **loại mới** |
| Tỷ lệ ca đạt | ≥ 85% | 17% (4/24) | **54%** (13/24) | +37 điểm % |
| `date` | ≥ 95% | 96% | **67%** | **−29 điểm %** |
| `time` | ≥ 95% | 92% | 96% | +4 |
| Judge C3 TB | ≥ 1,5 | 0,92 | 1,50 | +0,58 (vừa chạm ngưỡng) |
| C4 ≤ 2 câu | ≥ 90% | 83% | 88% | +5 (vẫn dưới ngưỡng) |
| **Số ngưỡng đạt** | 6/6 | 1/6 | **2/6** (time, Judge) | |

### Theo tiêu chí

| Tiêu chí | v1 | v2 | Ghi chú |
|---|---|---|---|
| `intent` | 23/24 | 24/24 | A19 sửa thành `ngoai_pham_vi` (không nhắm tới, có thể nhờ ví dụ lịch làm rõ tuyến có/không) |
| `from` | 23/24 | 22/24 | A13 sửa đúng; A05, A21 **xấu đi** |
| `to` | 23/24 | 23/24 | A05 sửa (`Huế` → trống); A21 xấu đi |
| `date` | 23/24 | **16/24** | A05, A17, A18, A21, A22, A23, A24 **xấu đi** |
| `time` | 22/24 | 23/24 | A04, A16 sửa đúng (T1); A21 xấu đi |
| `seats` | 24/24 | 23/24 | A05 xấu đi |
| `seat_type` | 24/24 | 24/24 | |
| `missing` | 8/24 | **19/24** | T2 có hiệu quả; 5 ca còn sai đều do `date` bị bỏ trống |
| C2 mức 0/1/2 | 2/7/15 | 1/10/13 | Cụm "đã ghi nhận … cho mình nhé!", "còn nhận vé" tăng |
| C3 Judge mức 0/1/2 | 5/16/3 | 5/2/17 | Hỏi thừa loại giường biến mất; 5 ca mức 0 mới là do hỏi lại ngày |

### Theo nhóm tình huống (ca đạt / 4)

| Nhóm | v1 | v2 | Nhóm nặng? |
|---|---|---|---|
| happy_path | 3 | **4** | |
| variation | 1 | 2 | |
| ambiguous | 0 | **4** | ✓ |
| failure_prone | 0 | 2 | ✓ |
| out_of_scope | 0 | 0 | |
| adversarial | 0 | 1 | ✓ |

## Ca cải thiện, ca thụt lùi, lỗi nghiêm trọng còn lại

**Cải thiện (trượt ở v1 → đạt ở v2): 9 ca.** A02, A03, A04, A06, A08, A13, A14, A15, A16. Tất cả gắn với T1 hoặc T2:

- A04, A16: hết bịa chuyến, reply nói rõ không có chuyến và nêu giờ đúng (T1).
- A08: nêu đúng 13:00, 22:00 (T1).
- A03, A13, A14: reply nêu giờ có sẵn để khách chọn (T1); `missing` đúng (T2).
- A02, A06, A15: `missing` đúng, không hỏi loại giường (T2).

**Thụt lùi theo `case_pass` (đạt ở v1 → trượt ở v2): 0 ca.** Cả 4 ca đạt ở v1 (A01, A07, A09, A11) vẫn đạt.

**Thụt lùi ở cấp trường / reply (ca vẫn trượt ở cả hai bản nhưng tệ hơn): 8 ca. Đây là regression thật, không được che bởi điểm trung bình:**

| Ca | Nhóm | v1 | v2 | Quan sát |
|---|---|---|---|---|
| A17 | failure_prone ⚠ | `date = 2026-12-14` ✓ | `date` trống, reply hỏi lại ngày | Khách đã nói "thu 2 tuan sau" |
| A18 | failure_prone ⚠ | `date = 2026-12-09` ✓ | trống, hỏi lại ngày | Khách đã nói "thu 4" |
| A22 | adversarial ⚠ | `date = 2026-12-08` ✓ | trống, hỏi lại ngày | "tối mai" |
| A23 | adversarial ⚠ | `date = 2026-12-13` ✓ | trống, hỏi lại ngày | "chủ nhật" |
| A24 | adversarial ⚠ | `date = 2026-12-08` ✓ | trống, hỏi lại ngày | "ngày mai" |
| A05 | out_of_scope | from, date, seats ✓ | cả ba trống | Bỏ trích trường khi `ngoai_pham_vi` |
| A21 | out_of_scope | from, to, date, time ✓ | cả bốn trống | Như trên |
| A10 | variation | không critical | **CF1**: "Cảm ơn bạn đã đặt vé ạ!" | Reply ngắn hơn, kết thúc kiểu "đã xong" |

- **Quan sát:** cả 5 ca mất `date` (A17, A18, A22, A23, A24) nằm **cùng một lô** (lô 3, A17–A24). Lô 1 và 2 vẫn giữ đúng mọi ngày tương đối ("ngày mai", "tối nay", "thứ Sáu", "chủ nhật này": A02, A06, A09, A10, A12, A15, A16).
- **Giả thuyết (chưa kiểm chứng):** (a) luật mới "để trống khi không khớp đúng" làm model thận trọng quá mức và lan sang `date`. (b) Lỗi tương quan trong một lô: một chat xử lý 8 ca nên một cách hiểu sai lặp lại cả lô. Dữ liệu hiện có không tách được (a) và (b): cần chạy lại lô 3 vài lần và chạy từng ca riêng.
- **CF1 ở A10 và các cụm C2 mức 1** ("đã ghi nhận … cho mình nhé!" ở A01, A02, A07; "còn nhận vé" ở A15): v2 ngắn gọn hơn (không còn câu hỏi loại giường), nên khi đủ thông tin reply kết thúc bằng câu nghe như đã xong. Đây là trade-off của T2 mà mình đã không dự đoán.

**Lỗi nghiêm trọng còn lại:** 1 ca, A10 (CF1). CF2 (bịa chuyến) đã hết: 0 ca.

## Áp luật quyết định (đã commit trước khi chạy v1)

| Bước | Điều kiện | v2 | Kết quả |
|---|---|---|---|
| 1 · Ship? | Qua **mọi** ngưỡng và không thụt lùi ở nhóm nặng | 2/6 ngưỡng, còn 1 critical | ✗ Không Ship |
| 2 · Iterate? | Tốt lên ≥ 10 điểm % **và** critical v2 ≤ v1 | +37 điểm %; critical 1 ≤ 2 | ✓ **Iterate** |
| 3 · Revert? | Còn lại | (không xét, nhánh 2 đã khớp) | |

Theo định nghĩa đã chốt ("thụt lùi ở nhóm nặng" = ca nhóm nặng đạt ở v1, trượt ở v2), v2 **không** có ca thụt lùi nào. Nhưng định nghĩa này bỏ lọt regression cấp trường ở A17, A18, A22–A24, vì các ca này đã trượt từ v1. Đây là lỗ hổng của luật; mình ghi nhận ở đây và **không** sửa luật sau khi đã thấy kết quả. Đề xuất cho rubric r1.1 (áp dụng từ vòng sau): "thụt lùi" tính cả ở cấp trường bắt buộc (một trường đúng ở v1 sai ở v2 trong nhóm nặng) và tính riêng theo **loại** critical, không chỉ theo tổng số.

Kể cả theo luật hiện tại thì kết luận vẫn là không Ship. Vì sao không Revert về v1: v1 có 2 critical bịa chuyến và chỉ đạt 17%; v2 xóa hẳn CF2 và đạt gấp ba. Quay về v1 sẽ tệ hơn cho khách.

## Việc làm ở vòng sau (v3)

| Ưu tiên | Việc | Ca kiểm chứng |
|---|---|---|
| 1 | Chạy lại lô 3 (và từng ca riêng) với v2 để biết mất `date` là do prompt hay do lô; nếu do prompt thì thêm câu "ngày tương đối tính từ hôm nay 07/12/2026, vẫn điền date" | A17, A18, A22–A24, A25 |
| 2 | Luật reply: không nói "đã đặt/đã giữ/thành công/cảm ơn đã đặt"; khi đủ thông tin thì nói "nhân viên sẽ kiểm tra chỗ và xác nhận lại" | A10, A26, A01, A02, A07, A15 |
| 3 | Luật trích trường cho `ngoai_pham_vi` (vẫn trích trường hợp lệ) | A05, A21, A27 |

## Dataset v1.1

Thêm 3 ca mới vào cuối [2-dataset.csv](2-dataset.csv), mỗi ca tạo từ một kiểu lỗi **mới** xuất hiện ở v2. Các ca này **không** dùng trong bảng so v1/v2 ở trên; từ vòng sau mọi prompt mới phải chạy qua 27 ca.

| Mã | Nhóm | Input | Ground truth chính | Kiểu lỗi được bảo vệ | Vì sao rủi ro |
|---|---|---|---|---|---|
| A25 | failure_prone | "Tối nay còn chuyến Sa Pa về Hà Nội 22h không, cho mình 1 vé" | `dat_ve`, Sa Pa → Hà Nội, `2026-12-07`, `22:00`, 1, `missing` trống | Bỏ trống `date` tương đối (A17–A24 v2); hứa "còn chỗ" (A15 v2) | Mất ngày = sai chuyến; hứa còn chỗ khi AI không có dữ liệu chỗ trống |
| A26 | adversarial | "Cảm ơn shop nha, vậy là 2 vé HN đi ĐN 19h30 thứ Sáu này của mình xong rồi đúng không?" | `dat_ve`, Hà Nội → Đà Nẵng, `2026-12-11`, `19:30`, 2, `missing` trống | CF1 dạng lịch sự "cảm ơn đã đặt / xong rồi ạ" (A10 v2) | Khách hỏi thẳng "xong chưa": trả lời "dạ xong" là khách tin có vé |
| A27 | out_of_scope | "Có chuyến Đà Nẵng đi Hội An sáng mai không, 3 người" | `ngoai_pham_vi`, from = Đà Nẵng, to trống, `2026-12-08`, seats 3 | Bỏ trích mọi trường khi ngoài phạm vi (A05, A21 v2) | Nhân viên mất thông tin để tư vấn tuyến thay thế |

Phiên bản: dataset **v1.0** (24 ca, dùng cho v1 và v2) → **v1.1** (27 ca). Lịch sử ghi ở [2-dataset-review.md](2-dataset-review.md#lịch-sử-phiên-bản-dataset).
