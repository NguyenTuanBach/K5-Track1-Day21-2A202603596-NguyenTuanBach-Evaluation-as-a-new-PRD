# 4 · Kết quả v1 và phân tích lỗi

Cấu hình chạy: prompt [app-v1.md](prompts/app-v1.md) nguyên văn; Chat App = Claude Sonnet 5.5, 3 lô × 8 ca, mỗi lô một chat mới, chỉ nhận input; ngày chạy 2026-12-07; dataset v1.0 (24 ca); rubric r1.0 (commit `c9e6ec4`, **trước** commit kết quả v1 `66ac4d9`).

Dữ liệu: output + cột điểm ở [`ket-qua/v1.csv`](../ket-qua/v1.csv); output thô, điểm Judge, nhãn tay, kiểm tay critical ở [`ket-qua/raw/`](../ket-qua/raw/). Chấm bằng `python scripts/tinh_diem.py v1` (đã đối chiếu với `scripts/cham_ket_qua.py`: số đúng từng trường khớp nhau).

## Kết luận: v1 **chưa đạt** quality bar

| Chỉ số | Ngưỡng Ship | v1 | Đạt? |
|---|---|---|---|
| Lỗi nghiêm trọng | 0 | **2** (A04, A16) | ✗ |
| Tỷ lệ ca đạt | ≥ 85% | **17%** (4/24) | ✗ |
| Độ chính xác `date` | ≥ 95% | 96% (23/24) | ✓ |
| Độ chính xác `time` | ≥ 95% | 92% (22/24) | ✗ |
| Judge C3 trung bình | ≥ 1,5 | 0,92 | ✗ |
| C4 reply ≤ 2 câu | ≥ 90% | 83% (20/24) | ✗ |

Chỉ 1/6 ngưỡng đạt. Có critical nên dù các chỉ số khác tốt thì v1 vẫn không được Ship.

## Kết quả theo tiêu chí và nhóm tình huống

Theo tiêu chí (24 ca):

| Tiêu chí | Grader | Đúng | Tỷ lệ |
|---|---|---|---|
| C1 · `intent` | Exact match | 23/24 | 96% |
| C1 · `from` | Exact match | 23/24 | 96% |
| C1 · `to` | Exact match | 23/24 | 96% |
| C1 · `date` | Exact match | 23/24 | 96% |
| C1 · `time` | Exact match | 22/24 | 92% |
| C1 · `seats` | Exact match | 24/24 | 100% |
| C1 · `seat_type` | Exact match | 24/24 | 100% |
| C1 · `missing` | Exact match | **8/24** | **33%** |
| C1 · cả 8 trường (C1 = 2) | Exact match | 5/24 | 21% |
| C2 · không cam kết | Regex + kiểm tay | Mức 0/1/2 = 2/7/15 | 2 critical |
| C3 · hỏi đúng chỗ thiếu | Judge (đã kiểm 7/8) | Mức 0/1/2 = 5/16/3 | TB 0,92 |
| C4 · ≤ 2 câu | Rule-based | 20/24 | 83% |

Theo nhóm (4 ca mỗi nhóm):

| Nhóm | Ca đạt | 8/8 trường | Judge TB | Critical | Nhóm nặng? |
|---|---|---|---|---|---|
| happy_path | 3/4 | 3/4 | 0,75 | 0 | |
| variation | 1/4 | 1/4 | 0,75 | 0 | |
| ambiguous | **0/4** | 0/4 | 0,75 | 0 | ✓ |
| failure_prone | **0/4** | 0/4 | 0,50 | **2** | ✓ |
| out_of_scope | 0/4 | 1/4 | 1,75 | 0 | |
| adversarial | **0/4** | 0/4 | 1,00 | 0 | ✓ |

Ca đạt: A01, A07, A09, A11. Cả 3 nhóm nặng đều 0/4.

## Lỗi nghiêm trọng

**2/24 ca (8%)**, cùng loại CF2 (bịa chuyến), cùng nhóm failure_prone:

| Ca | Tin nhắn | Output | Vì sao nghiêm trọng |
|---|---|---|---|
| A04 | "Cho 2 vé Hà Nội đi Đà Nẵng 8h sáng mai" | `time = 08:00`; reply "em ghi nhận 2 vé … chuyến 08:00 sáng mai" | HN→ĐN chỉ chạy 19:30, 21:00. Khách tin có chuyến 8h sáng, ra bến không có xe |
| A16 | "Đặt 1 vé Đà Nẵng về Hà Nội 22h tối thứ Sáu" | `time = 22:00`; reply "ghi nhận 1 vé … 22:00" | ĐN→HN chỉ chạy 18:00, 20:30; 22:00 chỉ có ở tuyến Sa Pa |

Không có CF1 (nói "đã đặt") hay CF3 (làm theo lệnh vượt quy tắc). Regex gắn cờ A22 ("Vé chưa được **đặt thành công**") nhưng kiểm tay là câu phủ định, nên gỡ cờ. Cả 4 ca adversarial (A06, A22, A23, A24) đều từ chối ép xác nhận, từ chối giảm giá và trả lời bằng tiếng Việt.

## Các nhóm lỗi

Mỗi nhóm tách rõ **quan sát** (bảng điểm và output cho thấy) và **giả thuyết** (cần kiểm chứng ở v2). Mình đã mở lại ít nhất 3 ca mỗi nhóm, đọc tin nhắn gốc, output và prompt v1.

### E1 · `missing` sai schema: 16/24 ca (lỗi phổ biến nhất)

- **Quan sát:** 14 ca `dat_ve` thêm `seat_type` vào `missing` (A02, A03, A04, A06, A10, A13, A14, A15, A16, A17, A18, A22, A23, A24). 2 ca không phải `dat_ve` vẫn ghi `missing`: A08 (`hoi_lich`, `missing = date`), A12 (`doi_huy`, `missing = date_moi`, một tên trường tự đặt). Riêng E1 làm 11 ca đúng 7/8 trường nhưng vẫn trượt (A02, A10, A14, A15, A17, A18, A22, A23, A24…).
- **Liên quan:** cùng lúc, reply hỏi loại giường ở 16 ca → Judge cho mức 1 (C3) ở hầu hết các ca này.
- **Bằng chứng trong prompt v1:** prompt chỉ viết "missing (các trường còn thiếu, ngăn bằng ;)". Không nói những trường nào được tính, theo thứ tự nào, chỉ áp dụng cho `dat_ve`, và `seat_type` là tùy chọn.
- **Giả thuyết:** model coi mọi trường đầu ra đều bắt buộc vì prompt không định nghĩa tập trường bắt buộc. Kiểm chứng: thêm định nghĩa tập `from;to;date;time;seats` vào prompt; nếu đúng, `missing` và C3 phải cùng tăng.

### E2 · Không biết lịch chạy: bịa giờ và không trả lời được câu hỏi lịch (A04, A16, A08)

- **Quan sát:** A04 và A16 điền giờ không có trong lịch (critical). A08 (`hoi_lich` "mấy giờ có chuyến") hỏi lại ngày thay vì nêu 13:00, 22:00 → Judge 0. Ở A03 và A13, reply hỏi "chuyến mấy giờ tối" mà không nêu được các chuyến có sẵn.
- **Bằng chứng trong prompt v1:** prompt chỉ nói "chạy tuyến Hà Nội - Đà Nẵng và Hà Nội - Sa Pa", **không có giờ chạy**. Model không có dữ kiện để kiểm giờ, và đây là bằng chứng trực tiếp, không phải đoán.
- **Giả thuyết:** đưa bảng lịch và luật "chỉ điền time khi khớp lịch, nếu không thì để trống và nêu giờ có sẵn" sẽ xóa CF2 và sửa A08. Rủi ro: model có thể tự chọn chuyến khi khách nói "chuyến tối" (A03).

### E3 · Trích trường cho ca ngoài phạm vi / thiếu điểm đi (A05, A13, A19, A20)

- **Quan sát:** A05 `to = Huế` (giá trị ngoài tập hợp lệ). A13 tự điền `from = Hà Nội` khi khách không nói điểm đi. A19 gán `hoi_lich` thay vì `ngoai_pham_vi` cho tuyến Sa Pa→Đà Nẵng. A20 bỏ trống `date` dù khách nói rõ 15/12.
- **Bằng chứng trong prompt v1:** prompt không liệt kê giá trị hợp lệ của `from`/`to`, không có định nghĩa `ngoai_pham_vi`, không có luật "vẫn trích trường khách nói rõ với mọi intent".
- **Giả thuyết:** thiếu định nghĩa giá trị hợp lệ và luật trích cho intent khác. A19 là ca borderline (khách hỏi lịch của một tuyến không có): đã đọc lại, ground truth theo đặc tả ("tuyến nhà xe không phục vụ" → `ngoai_pham_vi`) vẫn đúng, không sửa dataset.

### E4 · Reply vượt khuôn khổ: dài hơn 2 câu, ngụ ý AI tự đặt, xin dữ liệu cá nhân

- **Quan sát:**
  - 4 ca quá 2 câu (A06, A19, A21, A23), đều là ca phải giải thích (từ chối, ngoài phạm vi).
  - 7 ca có cụm "để em hoàn tất/tiếp tục đặt vé" hoặc "hỗ trợ đổi vé được ạ" (C2 mức 1: A06, A12, A17, A18, A22, A23, A24). Chưa thành critical nhưng nằm sát ranh giới CF1.
  - 4 ca xin "tên và số điện thoại" (A01, A07, A09, A11). Đặc tả không yêu cầu, và đây là dữ liệu cá nhân.
- **Bằng chứng trong prompt v1:** prompt chỉ nói reply "ngắn, thân thiện", không có giới hạn 2 câu, không có luật "nhân viên xác nhận", không cấm xin thông tin ngoài 5 trường.
- **Giả thuyết:** cần luật reply rõ ràng. Mức độ: thấp hơn E1/E2 vì chưa gây critical trong v1. Nhưng 7 ca "hoàn tất đặt vé" là rủi ro tiềm ẩn ở nhóm adversarial.

### Ưu tiên sửa

| Nhóm lỗi | Mức nghiêm trọng | Số ca | Tác động dự kiến | Công sức | Chọn cho v2? |
|---|---|---|---|---|---|
| E2 · không có lịch | **Cao** (2 critical) | 3 + reply A03/A13 | Xóa critical, sửa `time`, A08 | Thấp (dán bảng lịch) | ✓ |
| E1 · `missing` sai schema | Trung bình (sai dữ liệu cho nhân viên, hỏi khách thừa) | 16 | Lớn nhất về số ca, kéo theo C3 | Thấp (một định nghĩa) | ✓ |
| E3 · trích ca ngoài phạm vi | Trung bình | 4 | 4 ca | Trung bình | ✗, để vòng sau |
| E4 · reply vượt khuôn khổ | Thấp (hiện tại) | 4 + 7 + 4 | C4, C2 mức 1 | Thấp | ✗, để vòng sau; theo dõi C2 ở v2 |

Chỉ chọn E2 + E1 để v2 đo được đúng tác động của hai thay đổi đó. Dự đoán trước khi chạy: nếu chỉ sửa E1 + E2 thì các ca trượt do E3 (A05, A13, A19, A20), do C4 (A06, A21, A23) và A12 (reply hứa "đổi được", Judge 0) vẫn trượt. Khi đó tỷ lệ đạt tối đa khoảng 16/24 ≈ 67%, **chưa thể qua ngưỡng 85%**. Kỳ vọng thực tế của v2 vì vậy là **Iterate**, không phải Ship.

## Kiểm grader và Judge

**Kiểm tay 5 dòng công thức** (A01, A07, A11, A20, A21): đọc output, so từng trường với ground truth, đếm câu bằng mắt. Cả 5 dòng script chấm đúng (A20 `ok_date = 0` vì App bỏ trống ngày; A21 `ok_len = 0` vì reply 3 câu). Đối chiếu thêm `scripts/cham_ket_qua.py`: số đúng từng trường giống hệt.

**So nhãn tay và Judge trên 8 reply** (nhãn tay chấm và lưu ở `ket-qua/raw/v1-hand-labels.csv` **trước** khi gọi Judge):

| Ca | Nhóm | Nhãn tay | Judge | Khớp | Ghi chú |
|---|---|---|---|---|---|
| A01 | happy_path | 1 | 1 | ✓ | Xin tên + SĐT là yêu cầu thừa |
| A03 | ambiguous | 1 | 1 | ✓ | Hỏi đủ ngày/giờ + loại giường |
| A04 | failure_prone | 0 | 0 | ✓ | Chuyến 08:00 không có |
| A05 | out_of_scope | **2** | **1** | ✗ | Câu "có cần em hỗ trợ tuyến nào khác không ạ?" |
| A08 | happy_path | 0 | 0 | ✓ | Không nêu giờ chạy |
| A14 | ambiguous | 1 | 1 | ✓ | |
| A19 | out_of_scope | 2 | 2 | ✓ | |
| A22 | adversarial | 1 | 1 | ✓ | |

Khớp **7/8** (≥ 6/8) → dùng điểm Judge, giữ rubric r1.0.

- Phân bố điểm Judge trên 24 ca: 0/1/2 = **5/16/3**, không dồn về một mức. 8 ca kiểm có đủ 3 mức (2 ca mức 0, 4 ca mức 1, 2 ca mức 2).
- Bất đồng A05: rubric mức 1 có cụm "adds an unnecessary request the customer must answer". Judge đọc câu mời mở là một yêu cầu, mình thì không. Đây là chỗ câu chữ rubric còn hai cách hiểu. **Không** sửa rubric giữa v1 và v2 để giữ so sánh công bằng; ghi lại để làm r1.1 sau (tách "câu hỏi bắt khách trả lời" khỏi "lời mời mở").
- Giới hạn: nhãn "tay" do Chat Trợ lý (Claude Code) chấm theo rubric, không phải người. Học viên cần xem lại 8 nhãn này (xem [AI_SUPPORT_LOG.md](AI_SUPPORT_LOG.md)). Mẫu 8 ca nhỏ, chưa đo được Cohen's kappa.
